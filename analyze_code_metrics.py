#!/usr/bin/env python3
"""
Analisa métricas de código em repositórios Java.
Identifica: God Classes, Long Methods, e Complexidade Ciclomática (WMC).
"""

import os
import re
from pathlib import Path
from collections import defaultdict
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class MethodMetrics:
    name: str
    lines: int
    complexity: int  # Cyclomatic Complexity
    start_line: int
    
@dataclass
class ClassMetrics:
    name: str
    file_path: str
    total_lines: int
    methods: List[MethodMetrics]
    
    @property
    def method_count(self):
        return len(self.methods)
    
    @property
    def avg_method_length(self):
        if not self.methods:
            return 0
        return sum(m.lines for m in self.methods) / len(self.methods)
    
    @property
    def wmc(self):  # Weighted Method Complexity
        return sum(m.complexity for m in self.methods)

def count_cyclomatic_complexity(method_code: str) -> int:
    """
    Estima Complexidade Ciclomática contando decisões.
    CC = 1 + número de pontos de decisão
    """
    complexity = 1  # Base
    
    # Pontos de decisão
    decision_keywords = [
        r'\bif\s*\(',
        r'\belse\b',
        r'\belse\s+if\s*\(',
        r'\bswitch\s*\(',
        r'\bcase\s+',
        r'\bfor\s*\(',
        r'\bwhile\s*\(',
        r'\bdo\s*\{',
        r'\bcatch\s*\(',
        r'\?.*:',  # ternário
        r'\|\|',   # OR lógico
        r'&&',     # AND lógico
    ]
    
    for pattern in decision_keywords:
        complexity += len(re.findall(pattern, method_code, re.IGNORECASE))
    
    return complexity

def extract_methods(file_path: str) -> Tuple[str, List[MethodMetrics]]:
    """
    Extrai métricas de métodos de um arquivo Java.
    Retorna: (class_name, [MethodMetrics])
    """
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Encontrar nome da classe
    class_match = re.search(r'public\s+(?:abstract\s+)?(?:final\s+)?class\s+(\w+)', content)
    class_name = class_match.group(1) if class_match else "Unknown"
    
    # Encontrar métodos públicos, privados e protegidos
    # Pattern: modificador tipo nome(params)
    method_pattern = r'(?:public|private|protected)\s+(?:static\s+)?(?:final\s+)?(?:synchronized\s+)?(\w+\s+)?(\w+)\s*\([^)]*\)\s*(?:throws\s+[^{]+)?\{'
    
    methods = []
    lines = content.split('\n')
    
    for match in re.finditer(method_pattern, content):
        method_name = match.group(2)
        start_pos = content[:match.start()].count('\n')
        
        # Encontrar o final do método (próximo brace de fechamento no mesmo nível)
        brace_start = match.end() - 1
        brace_count = 1
        end_pos = brace_start
        
        for i, char in enumerate(content[brace_start + 1:], start=brace_start + 1):
            if char == '{':
                brace_count += 1
            elif char == '}':
                brace_count -= 1
                if brace_count == 0:
                    end_pos = i
                    break
        
        method_code = content[match.start():end_pos + 1]
        method_lines = method_code.count('\n')
        complexity = count_cyclomatic_complexity(method_code)
        
        if method_lines > 0 or method_name not in ['<init>', '<clinit>']:
            methods.append(MethodMetrics(
                name=method_name,
                lines=method_lines,
                complexity=complexity,
                start_line=start_pos + 1
            ))
    
    return class_name, methods

def analyze_directory(directory: str, include_patterns: List[str] = None) -> List[ClassMetrics]:
    """
    Analisa todos os arquivos .java em um diretório recursivamente.
    """
    if include_patterns is None:
        include_patterns = ['logic', 'importer', 'exporter', 'gui']
    
    results = []
    
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.java'):
                file_path = os.path.join(root, file)
                relative_path = os.path.relpath(file_path, directory)
                
                # Filtrar por padrões
                if not any(pattern in relative_path for pattern in include_patterns):
                    continue
                
                try:
                    class_name, methods = extract_methods(file_path)
                    
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        total_lines = len(f.readlines())
                    
                    if total_lines >= 400:  # Apenas classes grandes
                        results.append(ClassMetrics(
                            name=class_name,
                            file_path=relative_path,
                            total_lines=total_lines,
                            methods=methods
                        ))
                except Exception as e:
                    pass
    
    return results

def main():
    repo_path = r"C:\projetos\jabref-original"
    
    print("=" * 100)
    print("ANÁLISE DE MÉTRICAS DE CÓDIGO - JabRef")
    print("=" * 100)
    
    # Analisar jablib e jabgui
    results = []
    for module in ['jablib', 'jabgui']:
        module_path = os.path.join(repo_path, module, 'src', 'main', 'java')
        if os.path.exists(module_path):
            print(f"\nAnalisando {module}...")
            results.extend(analyze_directory(module_path))
    
    # Filtrar e ordenar
    # 1. God Classes (1000+ linhas)
    god_classes = [r for r in results if r.total_lines >= 1000]
    god_classes.sort(key=lambda x: x.total_lines, reverse=True)
    
    # 2. Classes com muitos métodos (50+)
    high_method_count = [r for r in results if r.method_count >= 50]
    high_method_count.sort(key=lambda x: x.method_count, reverse=True)
    
    # 3. Classes com WMC alto (100+)
    high_wmc = [r for r in results if r.wmc >= 100]
    high_wmc.sort(key=lambda x: x.wmc, reverse=True)
    
    # 4. Métodos grandes (100+ linhas)
    long_methods = []
    for cls in results:
        for method in cls.methods:
            if method.lines >= 100:
                long_methods.append((cls, method))
    long_methods.sort(key=lambda x: x[1].lines, reverse=True)
    
    # Relatório
    print("\n" + "=" * 100)
    print("TOP 20 GOD CLASSES (1000+ linhas)")
    print("=" * 100)
    for i, cls in enumerate(god_classes[:20], 1):
        print(f"\n{i}. {cls.name}")
        print(f"   Arquivo: {cls.file_path}")
        print(f"   Linhas: {cls.total_lines}")
        print(f"   Métodos: {cls.method_count}")
        print(f"   WMC Total: {cls.wmc}")
        print(f"   Linhas/Método: {cls.avg_method_length:.1f}")
    
    print("\n" + "=" * 100)
    print("TOP 20 CLASSES COM MUITOS MÉTODOS (50+)")
    print("=" * 100)
    for i, cls in enumerate(high_method_count[:20], 1):
        print(f"\n{i}. {cls.name}")
        print(f"   Arquivo: {cls.file_path}")
        print(f"   Métodos: {cls.method_count}")
        print(f"   Linhas: {cls.total_lines}")
        print(f"   WMC: {cls.wmc}")
    
    print("\n" + "=" * 100)
    print("TOP 20 CLASSES COM ALTA COMPLEXIDADE (WMC 100+)")
    print("=" * 100)
    for i, cls in enumerate(high_wmc[:20], 1):
        print(f"\n{i}. {cls.name}")
        print(f"   Arquivo: {cls.file_path}")
        print(f"   WMC Total: {cls.wmc}")
        print(f"   Métodos: {cls.method_count}")
        print(f"   Linhas: {cls.total_lines}")
    
    print("\n" + "=" * 100)
    print("TOP 20 LONG METHODS (100+ linhas)")
    print("=" * 100)
    for i, (cls, method) in enumerate(long_methods[:20], 1):
        print(f"\n{i}. {method.name}() em {cls.name}")
        print(f"   Arquivo: {cls.file_path}")
        print(f"   Linhas: {method.lines}")
        print(f"   Complexidade: {method.complexity}")
        print(f"   Linha: {method.start_line}")

if __name__ == '__main__':
    main()
