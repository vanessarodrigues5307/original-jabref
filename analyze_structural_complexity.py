#!/usr/bin/env python3
"""
Análise de Complexidade Estrutural - JabRef
Identifica métodos com problemas de aninhamento profundo, múltiplos retornos, etc.
"""

import os
import re
from pathlib import Path
from collections import defaultdict
from dataclasses import dataclass
from typing import List, Dict, Tuple

@dataclass
class MethodComplexity:
    file_path: str
    method_name: str
    start_line: int
    end_line: int
    nesting_depth: int
    return_count: int
    try_catch_count: int
    complex_boolean_count: int
    loc: int
    issues: List[str]
    severity: str  # CRITICAL, HIGH, MEDIUM

class StructuralComplexityAnalyzer:
    def __init__(self):
        self.results = []
        self.java_files = []
        
    def find_java_files(self, root_dir):
        """Find all Java files in the directory"""
        for root, dirs, files in os.walk(root_dir):
            # Skip build, test directories for production analysis focus
            dirs[:] = [d for d in dirs if d not in ['build', '.git', 'node_modules']]
            for file in files:
                if file.endswith('.java'):
                    self.java_files.append(os.path.join(root, file))
    
    def count_nesting_depth(self, code_block: str) -> int:
        """Calculate max nesting depth in a code block"""
        max_depth = 0
        current_depth = 0
        in_string = False
        in_comment = False
        escape_next = False
        
        for i, char in enumerate(code_block):
            # Handle escape sequences
            if escape_next:
                escape_next = False
                continue
            if char == '\\' and in_string:
                escape_next = True
                continue
            
            # Handle strings
            if char == '"' and not in_comment:
                in_string = not in_string
                continue
            
            # Handle comments (simplified)
            if not in_string:
                if i < len(code_block) - 1:
                    if code_block[i:i+2] == '//':
                        # Skip to end of line
                        end = code_block.find('\n', i)
                        if end != -1:
                            i = end
                        continue
                    elif code_block[i:i+2] == '/*':
                        in_comment = True
                        continue
                if code_block[i:i+2] == '*/':
                    in_comment = False
                    continue
            
            if not in_string and not in_comment:
                if char in '{(':
                    current_depth += 1
                    max_depth = max(max_depth, current_depth)
                elif char in '})':
                    current_depth = max(0, current_depth - 1)
        
        return max_depth
    
    def count_returns(self, method_body: str) -> int:
        """Count return statements"""
        # Remove strings and comments
        cleaned = self.remove_strings_and_comments(method_body)
        return len(re.findall(r'\breturn\b', cleaned))
    
    def count_try_catch(self, method_body: str) -> int:
        """Count try-catch blocks"""
        cleaned = self.remove_strings_and_comments(method_body)
        catches = len(re.findall(r'\bcatch\s*\(', cleaned))
        return catches
    
    def count_complex_booleans(self, method_body: str) -> int:
        """Count complex boolean expressions (multiple && or ||)"""
        cleaned = self.remove_strings_and_comments(method_body)
        # Count lines with both && and || or multiple operators
        complex_count = 0
        for line in cleaned.split('\n'):
            and_count = line.count('&&')
            or_count = line.count('||')
            if (and_count > 1) or (or_count > 1) or (and_count > 0 and or_count > 0):
                complex_count += 1
        return complex_count
    
    def remove_strings_and_comments(self, code: str) -> str:
        """Remove strings and comments from code"""
        result = []
        i = 0
        while i < len(code):
            # Skip strings
            if code[i] == '"':
                i += 1
                while i < len(code) and code[i] != '"':
                    if code[i] == '\\':
                        i += 2
                    else:
                        i += 1
                i += 1
            # Skip line comments
            elif i < len(code) - 1 and code[i:i+2] == '//':
                while i < len(code) and code[i] != '\n':
                    i += 1
            # Skip block comments
            elif i < len(code) - 1 and code[i:i+2] == '/*':
                while i < len(code) - 1 and code[i:i+2] != '*/':
                    i += 1
                i += 2
            else:
                result.append(code[i])
                i += 1
        return ''.join(result)
    
    def extract_methods(self, file_path: str) -> List[Tuple[str, int, int, str]]:
        """Extract methods from Java file"""
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        methods = []
        # Pattern to find method declarations
        pattern = r'(public|private|protected)?\s+(?:static)?\s+(?:\w+[\[\]]*\s+)?(\w+)\s*\([^)]*\)\s*(?:throws[^{]*)?{'
        
        for match in re.finditer(pattern, content):
            method_name = match.group(2)
            start_pos = match.end() - 1  # Position of opening brace
            
            # Find matching closing brace
            brace_count = 1
            pos = start_pos + 1
            while pos < len(content) and brace_count > 0:
                if content[pos] == '{':
                    brace_count += 1
                elif content[pos] == '}':
                    brace_count -= 1
                pos += 1
            
            if brace_count == 0:
                method_body = content[start_pos:pos]
                start_line = content[:start_pos].count('\n') + 1
                end_line = content[:pos].count('\n') + 1
                methods.append((method_name, start_line, end_line, method_body))
        
        return methods
    
    def analyze_file(self, file_path: str):
        """Analyze a single Java file"""
        try:
            methods = self.extract_methods(file_path)
            
            for method_name, start_line, end_line, method_body in methods:
                loc = end_line - start_line
                
                # Skip tiny methods
                if loc < 3:
                    continue
                
                nesting_depth = self.count_nesting_depth(method_body)
                return_count = self.count_returns(method_body)
                try_catch_count = self.count_try_catch(method_body)
                complex_bool_count = self.count_complex_booleans(method_body)
                
                issues = []
                severity = "LOW"
                
                # Check for issues
                if nesting_depth >= 5:
                    issues.append(f"Deep nesting: {nesting_depth} levels")
                    severity = "CRITICAL"
                elif nesting_depth >= 4:
                    issues.append(f"Moderate nesting: {nesting_depth} levels")
                    severity = "HIGH"
                
                if return_count >= 5:
                    issues.append(f"Multiple returns: {return_count}")
                    if severity == "LOW":
                        severity = "CRITICAL"
                elif return_count >= 3:
                    issues.append(f"Multiple returns: {return_count}")
                    if severity == "LOW":
                        severity = "HIGH"
                
                if try_catch_count >= 3:
                    issues.append(f"Multiple try-catch: {try_catch_count}")
                    severity = "CRITICAL"
                elif try_catch_count >= 2:
                    issues.append(f"Multiple try-catch: {try_catch_count}")
                    if severity == "LOW":
                        severity = "HIGH"
                
                if complex_bool_count >= 5:
                    issues.append(f"Complex booleans: {complex_bool_count} lines")
                    if severity != "CRITICAL":
                        severity = "HIGH"
                elif complex_bool_count >= 3:
                    issues.append(f"Complex booleans: {complex_bool_count} lines")
                    if severity == "LOW":
                        severity = "MEDIUM"
                
                if loc > 150:
                    issues.append(f"Long method: {loc} LOC")
                    if severity == "LOW":
                        severity = "HIGH"
                
                if issues:
                    complexity = MethodComplexity(
                        file_path=file_path,
                        method_name=method_name,
                        start_line=start_line,
                        end_line=end_line,
                        nesting_depth=nesting_depth,
                        return_count=return_count,
                        try_catch_count=try_catch_count,
                        complex_boolean_count=complex_bool_count,
                        loc=loc,
                        issues=issues,
                        severity=severity
                    )
                    self.results.append(complexity)
        
        except Exception as e:
            print(f"Error analyzing {file_path}: {e}")
    
    def run(self, root_dir: str):
        """Run analysis"""
        print("Scanning Java files...")
        self.find_java_files(root_dir)
        print(f"Found {len(self.java_files)} Java files")
        
        print("Analyzing complexity...")
        for i, java_file in enumerate(self.java_files):
            if i % 50 == 0:
                print(f"  Processed {i}/{len(self.java_files)}")
            self.analyze_file(java_file)
        
        # Sort by severity and then by max metric
        severity_order = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2}
        self.results.sort(key=lambda x: (
            severity_order.get(x.severity, 3),
            -(x.nesting_depth + x.return_count * 2 + x.try_catch_count * 2),
            -x.loc
        ))
        
        return self.results
    
    def report(self, top_n: int = 20):
        """Generate report"""
        print("\n" + "="*100)
        print("TOP STRUCTURAL COMPLEXITY ISSUES - JabRef Repository")
        print("="*100)
        
        for i, result in enumerate(self.results[:top_n], 1):
            rel_path = result.file_path.replace('\\', '/').split('jabref-original/')[-1]
            print(f"\n{i}. [{result.severity}] {result.method_name}()")
            print(f"   File: {rel_path}")
            print(f"   Lines: {result.start_line}-{result.end_line} ({result.loc} LOC)")
            print(f"   Metrics:")
            print(f"     • Nesting Depth: {result.nesting_depth}")
            print(f"     • Return Points: {result.return_count}")
            print(f"     • Try-Catch Blocks: {result.try_catch_count}")
            print(f"     • Complex Boolean Lines: {result.complex_boolean_count}")
            print(f"   Issues:")
            for issue in result.issues:
                print(f"     ⚠ {issue}")

def main():
    analyzer = StructuralComplexityAnalyzer()
    root = r"c:\projetos\jabref-original\jablib\src\main\java"
    
    print(f"Starting analysis of: {root}")
    results = analyzer.run(root)
    
    print(f"\nTotal methods with issues: {len(results)}")
    
    # Summary by severity
    critical = sum(1 for r in results if r.severity == "CRITICAL")
    high = sum(1 for r in results if r.severity == "HIGH")
    medium = sum(1 for r in results if r.severity == "MEDIUM")
    
    print(f"\nSummary:")
    print(f"  CRITICAL: {critical}")
    print(f"  HIGH: {high}")
    print(f"  MEDIUM: {medium}")
    
    analyzer.report(top_n=20)
    
    # Save full results
    with open('COMPLEXITY_STRUCTURAL_ANALYSIS.txt', 'w') as f:
        f.write("="*100 + "\n")
        f.write("FULL STRUCTURAL COMPLEXITY ANALYSIS\n")
        f.write("="*100 + "\n\n")
        
        for i, result in enumerate(self.results, 1):
            rel_path = result.file_path.replace('\\', '/').split('jabref-original/')[-1]
            f.write(f"{i}. [{result.severity}] {result.method_name}() in {rel_path}:{result.start_line}\n")
            f.write(f"   Nesting: {result.nesting_depth} | Returns: {result.return_count} | Try-Catch: {result.try_catch_count} | Bool Lines: {result.complex_boolean_count} | LOC: {result.loc}\n")
            for issue in result.issues:
                f.write(f"   - {issue}\n")
            f.write("\n")
    
    print("\nFull report saved to: COMPLEXITY_STRUCTURAL_ANALYSIS.txt")

if __name__ == "__main__":
    main()
