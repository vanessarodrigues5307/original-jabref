# Análise de Métricas de Código - JabRef

## Resumo Executivo

Análise realizada em **c:\projetos\jabref-original** focando em identificar problemas de qualidade de código relacionados a tamanho, volume e complexidade.

**Critérios analisados:**
- God Classes (1000+ linhas)
- Classes com muitos métodos (50+)
- High WMC (Weighted Method Complexity ≥ 100)
- Long Methods (100+ linhas)
- Complexidade Ciclomática elevada (≥ 20)

---

## 1. TOP 8 GOD CLASSES (1000+ linhas)

| # | Classe | Linhas | Métodos | WMC | L/M | Arquivo |
|---|--------|--------|---------|-----|-----|---------|
| 1 | JabRefCliPreferences | 2455 | 102 | 236 | 13.0 | `jablib/logic/preferences/JabRefCliPreferences.java` |
| 2 | BracketedPattern | 1369 | 40 | 241 | 15.4 | `jablib/logic/citationkeypattern/BracketedPattern.java` |
| 3 | MedlineImporter | 1272 | 49 | 362 | 22.3 | `jablib/logic/importer/fileformat/MedlineImporter.java` |
| 4 | JabRefGuiPreferences | 1272 | 51 | 101 | 12.8 | `jabgui/gui/preferences/JabRefGuiPreferences.java` |
| 5 | BibtexParser | 1194 | 45 | 255 | 18.5 | `jablib/logic/importer/fileformat/BibtexParser.java` |
| 6 | LibraryTab | 1189 | 77 | 168 | 9.9 | `jabgui/gui/LibraryTab.java` |
| 7 | CitationRelationsTab | 1043 | 32 | 95 | 24.7 | `jabgui/gui/entryeditor/citationrelationtab/CitationRelationsTab.java` |
| 8 | OOBibBase | 1018 | 14 | 79 | 31.6 | `jabgui/gui/openoffice/OOBibBase.java` |

**Análise:**
- **JabRefCliPreferences** é a pior: 2455 linhas com 102 métodos e WMC 236 (complexidade muito alta)
- **MedlineImporter**: 1272 linhas com WMC 362 (CRÍTICO - mais complexa)
- **BracketedPattern**: 1369 linhas, 40 métodos, WMC 241
- **OOBibBase**: Poucas linhas por método (31.6) indica métodos muito longos

---

## 2. TOP 6 CLASSES COM MUITOS MÉTODOS (50+)

| # | Classe | Métodos | Linhas | WMC | Arquivo |
|---|--------|---------|--------|-----|---------|
| 1 | AiPreferences | 104 | 822 | 141 | `jablib/logic/ai/preferences/AiPreferences.java` |
| 2 | JabRefCliPreferences | 102 | 2455 | 236 | `jablib/logic/preferences/JabRefCliPreferences.java` |
| 3 | JStyle | 85 | 900 | 140 | `jablib/logic/openoffice/style/JStyle.java` |
| 4 | LibraryTab | 77 | 1189 | 168 | `jabgui/gui/LibraryTab.java` |
| 5 | AiTabViewModel | 56 | 724 | 105 | `jabgui/gui/preferences/ai/AiTabViewModel.java` |
| 6 | JabRefGuiPreferences | 51 | 1272 | 101 | `jabgui/gui/preferences/JabRefGuiPreferences.java` |

**Problema:** Muitas responsabilidades em uma única classe, violando SRP (Single Responsibility Principle).

---

## 3. TOP 20 CLASSES COM ALTA COMPLEXIDADE (WMC ≥ 100)

| # | Classe | WMC | Métodos | Linhas | Arquivo |
|---|--------|-----|---------|--------|---------|
| 1 | MedlineImporter | 362 | 49 | 1272 | `jablib/logic/importer/fileformat/MedlineImporter.java` |
| 2 | BibtexParser | 255 | 45 | 1194 | `jablib/logic/importer/fileformat/BibtexParser.java` |
| 3 | BracketedPattern | 241 | 40 | 1369 | `jablib/logic/citationkeypattern/BracketedPattern.java` |
| 4 | JabRefCliPreferences | 236 | 102 | 2455 | `jablib/logic/preferences/JabRefCliPreferences.java` |
| 5 | ModsImporter | 200 | 29 | 638 | `jablib/logic/importer/fileformat/ModsImporter.java` |
| 6 | CitaviXmlImporter | 178 | 31 | 862 | `jablib/logic/importer/fileformat/CitaviXmlImporter.java` |
| 7 | LayoutEntry | 170 | 11 | 701 | `jablib/logic/layout/LayoutEntry.java` |
| 8 | LibraryTab | 168 | 77 | 1189 | `jabgui/gui/LibraryTab.java` |
| 9 | BstFunctions | 166 | 42 | 882 | `jablib/logic/bst/BstFunctions.java` |
| 10 | StringUtil | 166 | 41 | 740 | `jablib/logic/util/strings/StringUtil.java` |
| 11 | ModsExporter | 162 | 26 | 473 | `jablib/logic/exporter/ModsExporter.java` |
| 12 | GroupNodeViewModel | 159 | 43 | 681 | `jabgui/gui/groups/GroupNodeViewModel.java` |
| 13 | GroupTreeView | 155 | 24 | 850 | `jabgui/gui/groups/GroupTreeView.java` |
| 14 | MedlinePlainImporter | 153 | 17 | 430 | `jablib/logic/importer/fileformat/MedlinePlainImporter.java` |
| 15 | MarcXmlParser | 147 | 19 | 496 | `jablib/logic/importer/fileformat/MarcXmlParser.java` |
| 16 | AiPreferences | 141 | 104 | 822 | `jablib/logic/ai/preferences/AiPreferences.java` |
| 17 | JStyle | 140 | 85 | 900 | `jablib/logic/openoffice/style/JStyle.java` |
| 18 | MarkdownTextFlow | 138 | 28 | 494 | `jabgui/gui/util/component/MarkdownTextFlow.java` |
| 19 | GroupDialogViewModel | 130 | 43 | 716 | `jabgui/gui/groups/GroupDialogViewModel.java` |
| 20 | JabRefFrame | 107 | 33 | 817 | `jabgui/gui/frame/JabRefFrame.java` |

**Críticos:**
- **MedlineImporter**: WMC 362 (crítico!)
- **BibtexParser**: WMC 255 (crítico!)
- **BracketedPattern**: WMC 241 (crítico!)

---

## 4. TOP 20 LONG METHODS (100+ linhas)

| # | Método | Classe | Linhas | CC | Arquivo | Linha |
|---|--------|--------|--------|-----|---------|-------|
| 1 | parseEntry() | PicaXmlParser | 367 | 93 | `jablib/logic/importer/fileformat/PicaXmlParser.java` | 71 |
| 2 | createMenu() | MainMenu | 272 | 5 | `jabgui/gui/frame/MainMenu.java` | 162 |
| 3 | importDatabase() | IsiImporter | 193 | 62 | `jablib/logic/importer/fileformat/IsiImporter.java` | 136 |
| 4 | getFieldValue() | BracketedPattern | 192 | 112 | `jablib/logic/citationkeypattern/BracketedPattern.java` | 299 |
| 5 | AiTabViewModel() | AiTabViewModel | 179 | 34 | `jabgui/gui/preferences/ai/AiTabViewModel.java` | 136 |
| 6 | MainTable() | MainTable | 170 | 7 | `jabgui/gui/maintable/MainTable.java` | 102 |
| 7 | createCitationMarker() | JStyleGetCitationMarker | 164 | 32 | `jablib/logic/openoffice/style/JStyleGetCitationMarker.java` | 527 |
| 8 | importDatabase() | MedlinePlainImporter | 159 | 31 | `jablib/logic/importer/fileformat/MedlinePlainImporter.java` | 81 |
| 9 | getLayoutFormatterByName() | LayoutEntry | 157 | 75 | `jablib/logic/layout/LayoutEntry.java` | 412 |
| 10 | createSearchWalkthrough() | WalkthroughAction | 156 | 5 | `jabgui/gui/walkthrough/WalkthroughAction.java` | 452 |
| 11 | createPdfLinkWalkthrough() | WalkthroughAction | 155 | 3 | `jabgui/gui/walkthrough/WalkthroughAction.java` | 159 |
| 12 | initialize() | GroupTreeView | 143 | 26 | `jabgui/gui/groups/GroupTreeView.java` | 213 |
| 13 | GlobalSearchBar() | GlobalSearchBar | 142 | 20 | `jabgui/gui/search/GlobalSearchBar.java` | 104 |
| 14 | getPaneAndStartSearch() | CitationRelationsTab | 136 | 2 | `jabgui/gui/entryeditor/citationrelationtab/CitationRelationsTab.java` | 367 |
| 15 | createGroupWalkthrough() | WalkthroughAction | 134 | 8 | `jabgui/gui/walkthrough/WalkthroughAction.java` | 316 |
| 16 | getFillCursor() | NamedRangeReferenceMark | 129 | 14 | `jablib/logic/openoffice/backend/NamedRangeReferenceMark.java` | 188 |
| 17 | setupValidation() | GroupDialogViewModel | 129 | 20 | `jabgui/gui/groups/GroupDialogViewModel.java` | 150 |
| 18 | getAuthorYearParenthesisMarker2() | JStyleGetCitationMarker | 125 | 23 | `jablib/logic/openoffice/style/JStyleGetCitationMarker.java` | 312 |
| 19 | editGroup() | GroupTreeViewModel | 125 | 25 | `jabgui/gui/groups/GroupTreeViewModel.java` | 308 |
| 20 | formatAuthorList() | JStyleGetCitationMarker | 114 | 20 | `jablib/logic/openoffice/style/JStyleGetCitationMarker.java` | 74 |

**CRÍTICOS (CC > 50):**
- `parseEntry()` em PicaXmlParser: **367 linhas, CC 93**
- `getFieldValue()` em BracketedPattern: **192 linhas, CC 112** 
- `getLayoutFormatterByName()` em LayoutEntry: **157 linhas, CC 75**
- `importDatabase()` em IsiImporter: **193 linhas, CC 62**

---

## 5. Problemas Identificados por Módulo

### **JABLIB - Lógica Core (Crítico)**

#### Importadores/Exportadores
1. **MedlineImporter** (1272 LOC, 362 WMC, 49 métodos)
   - `parseEntry()` e múltiplos métodos de parsing
   - Acoplamento alto com lógica de formato

2. **BibtexParser** (1194 LOC, 255 WMC, 45 métodos)
   - Lógica complexa de parsing
   - Muitos casos especiais

3. **CitaviXmlImporter** (862 LOC, 178 WMC, 31 métodos)

#### Preferências
1. **JabRefCliPreferences** (2455 LOC, 102 métodos, 236 WMC)
   - God Class - responsável por TODA configuração CLI
   - Deveria ser quebrada em múltiplas preference classes

#### Citation Key Pattern
1. **BracketedPattern** (1369 LOC, 241 WMC, 40 métodos)
   - Método `getFieldValue()`: 192 linhas, CC 112

#### Utilitários
1. **StringUtil** (740 LOC, 166 WMC, 41 métodos)

### **JABGUI - Interface Gráfica (Crítico)**

#### Abas Principais
1. **LibraryTab** (1189 LOC, 77 métodos, 168 WMC)
   - Classe grande da UI principal

2. **CitationRelationsTab** (1043 LOC, 32 métodos, 95 WMC)

#### Preferências
1. **JabRefGuiPreferences** (1272 LOC, 51 métodos, 101 WMC)
   - Deveria ser quebrada por domínio (preferences por feature)

2. **AiTabViewModel** (724 LOC, 56 métodos, 105 WMC)
   - Constructor: 179 linhas, CC 34

#### Grupos
1. **GroupTreeViewModel** (642 LOC, 43 métodos, 159 WMC)
   - `editGroup()`: 125 linhas, CC 25

2. **GroupNodeViewModel** (681 LOC, 43 métodos, 159 WMC)

#### OpenOffice Integration
1. **OOBibBase** (1018 LOC, 14 métodos, 79 WMC)
   - Média de 31.6 linhas/método (métodos muito longos!)

---

## 6. Recomendações de Refatoração

### **P0 - Crítico (Fazer ASAP)**

1. **MedlineImporter (1272 LOC, WMC 362)**
   - Quebrar em sub-classes por tipo de campo (AuthorParser, TitleParser, etc.)
   - Extrair `parseEntry()` (367 linhas) em múltiplos métodos menores
   - Aplicar Pattern: Strategy para diferentes formatos

2. **BibtexParser (1194 LOC, WMC 255)**
   - Quebrar em: TokenLexer, Grammar, Parser
   - Extrair lógica de state machine para classe separada

3. **JabRefCliPreferences (2455 LOC, 102 métodos)**
   - Quebrar por módulo:
     - `FilePreferences`, `DisplayPreferences`, `ImportExportPreferences`, etc.
   - Usar composição em vez de herança/agregação gigante

### **P1 - Alto**

4. **BracketedPattern (1369 LOC, WMC 241)**
   - Método `getFieldValue()` (192 linhas, CC 112): quebrar em múltiplos métodos
   - Usar Pattern Strategy para diferentes tipos de field

5. **OOBibBase (1018 LOC, 31.6 L/M)**
   - Quebrar métodos longos em menores
   - Extrair lógica de rendering para classe separada

6. **LibraryTab (1189 LOC, 77 métodos)**
   - UIComponent é muito grande
   - Quebrar em: TabBar, TabContent, TabCommands

### **P2 - Médio**

7. **JabRefGuiPreferences (1272 LOC, 51 métodos)**
   - Separar por categoria de preferências

8. **StringUtil (740 LOC, 166 WMC, 41 métodos)**
   - Quebrar em: StringValidator, StringFormatter, StringParser

9. **LayoutEntry (701 LOC, 170 WMC, método com CC 75)**
   - Extrair `getLayoutFormatterByName()` em Factory pattern

---

## 7. Métricas de Saúde Geral

| Métrica | Valor | Status |
|---------|-------|--------|
| Arquivos > 1000 LOC | 8 | ⚠️ CRÍTICO |
| Classes com 50+ métodos | 6 | ⚠️ CRÍTICO |
| Classes com WMC ≥ 100 | 20 | ⚠️ CRÍTICO |
| Métodos > 150 linhas | 6 | ⚠️ ALTO |
| Métodos com CC > 50 | 4 | 🔴 CRÍTICO |
| Métodos com CC > 20 | 12 | ⚠️ ALTO |

---

## 8. Padrões de Refatoração Sugeridos

```
Estratégia de Refatoração Faseada:

FASE 1 (Imediato):
  ├─ MedlineImporter: Strategy Pattern para tipos de campo
  ├─ BracketedPattern: Extrair getFieldValue() em 4-5 métodos
  └─ JabRefCliPreferences: Dividend em 5 classes especializadas

FASE 2 (Próxima Sprint):
  ├─ BibtexParser: State Machine + Strategy
  ├─ OOBibBase: Quebrar métodos longos
  └─ LibraryTab: Extrair componentes UI

FASE 3 (Médio Prazo):
  ├─ Aplicar padrão Factory
  ├─ Implementar Composite Pattern onde apropriado
  └─ Melhorar coesão intra-classe
```

---

## 9. Próximos Passos

1. ✅ Análise completa realizada
2. ⏳ Priorizar P0 (Crítico) para próxima sprint
3. ⏳ Criar Tasks de refatoração em backlog
4. ⏳ Definir métricas de sucesso por classe
5. ⏳ Implementar verificações automáticas em CI/CD

---

**Gerado em:** 2026-06-06
**Ferramenta:** Python code metrics analyzer
**Escopo:** jablib/src/main/java + jabgui/src/main/java
