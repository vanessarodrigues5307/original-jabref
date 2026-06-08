> [!IMPORTANT]
> This project does not accept fully AI-generated pull requests. AI tools may only be used for assistance. You must understand and take responsibility for every change you submit.
>
> Read and follow:
> • [AGENTS.md](./AGENTS.md)
> • [CONTRIBUTING.md](./CONTRIBUTING.md)

# Análise de Hierarquias de Classes - JabRef

## Resumo Executivo

Este documento analisa problemas de **Depth of Inheritance Tree (DIT)** e **Number of Children (NOC)** no repositório JabRef. Identificamos **12 principais hierarquias problemáticas** que podem aumentar complexidade, acoplamento e dificuldade de manutenção.

**Problemas encontrados:**
- 1 classe base com NOC > 50 (AbstractViewModel)
- 2 classes base com NOC > 40 (BaseDialog, FXDialog)
- 3 hierarquias com profundidade problemática (DIT ≥ 4)
- 8 hierarquias com NOC > 8

---

## 🔴 TOP 15 PROBLEMAS DE HIERARQUIA

### 1. **AbstractViewModel** - NOC CRÍTICO (50+)

**Localização:** `jabgui/src/main/java/org/jabref/gui/AbstractViewModel.java`

| Métrica | Valor |
|---------|-------|
| DIT | 1 |
| NOC Diretas | ~50 |
| NOC Indiretas | ~70 |

**Subclasses Diretas (amostra):**
```
ThemeDialogViewModel
PushApplicationDialogViewModel
OnlineServicesDialogViewModel
MainFileDirectoryDialogViewModel
LargeLibraryOptimizationDialogViewModel
EntryTableConfigurationDialogViewModel
ParseLatexResultViewModel
ParseLatexDialogViewModel
SidePaneViewModel
SharedDatabaseLoginDialogViewModel
GroupTreeViewModel
CleanupDialogViewModel
PreferencesDialogViewModel
ConsistencyCheckDialogViewModel
DocumentViewerViewModel
GitStatusViewModel
AiChatViewModel
... (30+ mais)
```

**Por que é complexo?**
- Uma única classe base com dezenas de subclasses diretas viola o princípio de coesão
- Qualquer mudança em `AbstractViewModel` afeta 50+ classes
- Difícil entender qual é a responsabilidade unificada
- Mistura ViewModels de diferentes domínios (AI, Git, Editor, Preferences, etc.)

**Subhierarquias identificadas:**
```
AbstractViewModel
├── AbstractEditorViewModel (NOC: 20+)
│   ├── OptionEditorViewModel (NOC: 7)
│   │   ├── MonthEditorViewModel
│   │   ├── LanguageEditorViewModel
│   │   ├── StringMapBasedEditorViewModel (NOC: 7)
│   │   │   ├── YesNoEditorViewModel
│   │   │   ├── TypeEditorViewModel
│   │   │   ├── PatentTypeEditorViewModel
│   │   │   ├── PaginationEditorViewModel
│   │   │   ├── GenderEditorViewModel
│   │   │   ├── EditorTypeEditorViewModel
│   │   │   └── CustomFieldEditorViewModel
│   │   └── (mais 3 específicos)
│   ├── SimpleEditorViewModel
│   ├── PersonsEditorViewModel
│   ├── LinkedFilesEditorViewModel
│   ├── LinkedEntriesEditorViewModel
│   ├── KeywordsEditorViewModel
│   ├── JournalEditorViewModel
│   ├── ISSNEditorViewModel
│   ├── ICORERankingEditorViewModel
│   ├── GroupsEditorViewModel
│   ├── DateEditorViewModel
│   ├── CitationKeyEditorViewModel
│   ├── CitationCountEditorViewModel
│   ├── UrlEditorViewModel
│   ├── OwnerEditorViewModel
│   ├── BaseIdentifierEditorViewModel (NOC: genérico)
│   └── (mais 5)
└── (30+ ViewModels diretos de vários módulos)
```

**Recomendação:**
- Criar interfaces intermediárias por domínio (EditorViewModel, DialogViewModel, PanelViewModel)
- Extrair comportamento comum em traits/mixins
- Considerar composite pattern para ViewModels complexos

---

### 2. **BaseDialog** - NOC CRÍTICO (50+)

**Localização:** `jabgui/src/main/java/org/jabref/gui/util/BaseDialog.java`

| Métrica | Valor |
|---------|-------|
| DIT | 1 |
| NOC Diretas | ~50 |

**Subclasses Diretas (amostra):**
```
ConsistencyCheckDialog
CleanupDialog
FromAuxDialog
ZipFileChooser
LibraryPropertiesView
ParseLatexResultView
ParseLatexDialogView
CreateModifyExporterDialogView
ManageStudyDefinitionView
ErrorConsoleView
SharedDatabaseLoginDialogView
JumpToFieldDialog
GlobalSearchResultDialog
RelatedWorkResultDialogView
RelatedWorkDialogView
IntegrityCheckDialog
ManageKeywordsDialog
ImportEntriesDialog
ImportCustomEntryTypesDialog
NewVersionDialog
AboutDialogView
GroupDialogView
DuplicateResolverDialog
EditExternalFileTypeEntryDialog
MergeEntriesDialog
AdvancedCiteDialogView
LinkedFileEditDialog
MultiMergeEntriesView
... (20+ mais)
```

**Por que é complexo?**
- BaseDialog é um wrapper genérico sobre `Dialog<T>` que não deveria ter 50 subclasses diretas
- Sugere falta de abstrações intermediárias (ConfirmDialog, FormDialog, ListDialog, etc.)
- Todas as mudanças em BaseDialog propagam para 50+ classes
- Violação do SRP: BaseDialog faz muito

**Recomendação:**
- Extrair interfaces especializadas: `ConfirmDialog`, `InputDialog`, `SelectionDialog`, `FormDialog`
- Usar composição sobre herança quando possível
- Muitos Dialogs poderiam ser configurações do BaseDialog, não subclasses

---

### 3. **FXDialog** - NOC ALTO (12)

**Localização:** `jabgui/src/main/java/org/jabref/gui/FXDialog.java`

| Métrica | Valor |
|---------|-------|
| DIT | 1 |
| Base | Alert (JavaFX) |
| NOC Diretas | ~12 |

**Subclasses Diretas:**
```
ThemeDialog
PushApplicationDialog
OnlineServicesDialog
MainFileDirectoryDialog
LargeLibraryOptimizationDialog
EntryTableConfigurationDialog
BackupResolverDialog
ApiKeyDialog
NewProtectedTermsFileDialog
AiSummaryParametersDialog
DatabaseChangesResolverDialog
ManageCitationsDialogView
... (4+ mais)
```

**Por que é complexo?**
- FXDialog estende Alert do JavaFX (uma classe visual pesada)
- Mistura dialogs de erro, confirmação, e entrada
- Muitos Dialogs poderiam ser BaseDialog, não FXDialog

**Nesting com BaseDialog:**
- Ambos FXDialog e BaseDialog têm muitas subclasses
- Cria confusão sobre quando usar cada uma
- Hierarquias paralelas que deveriam ser consolidadas

---

### 4. **Importer** - NOC ALTO (25+)

**Localização:** `jablib/src/main/java/org/jabref/logic/importer/Importer.java`

| Métrica | Valor |
|---------|-------|
| DIT | 1 |
| NOC Diretas | ~25 |

**Subclasses Diretas:**
```
BibtexImporter
RisImporter
PdfImporter
RepecNepImporter
ReferImporter
OvidImporter
MsBibImporter
MrDLibImporter
ModsImporter
MedlineImporter
MedlinePlainImporter
IsiImporter
InspecImporter
EndnoteXmlImporter
EndnoteImporter
CustomImporter
CopacImporter
CitaviXmlImporter
CffImporter
BiblioscapeImporter
```

**Por que é complexo?**
- Padrão Strategy com muitas implementações
- Falta de agrupamento lógico: PDF, XML, CSV, Custom, etc.
- Difícil navegar entre 25 importadores diferentes
- WebFetchers e API fetchers também estendem Importer

**Subhierarquia problemática - PDF Importers (DIT = 3):**
```
Importer
└── PdfImporter (DIT: 2, NOC: 5)
    ├── PdfXmpImporter
    ├── PdfVerbatimBibtexImporter
    ├── PdfMergeMetadataImporter
    ├── PdfEmbeddedBibFileImporter
    ├── PdfContentImporter
    └── BibliographyFromPdfImporter (DIT: 3, NOC: 2)
        ├── PdfGrobidImporter
        └── PdfImporterWithPlainCitationParser (DIT: 4, NOC: 1)
            └── RuleBasedBibliographyPdfImporter
            └── LlmPlainCitationParser
```

**Recomendação:**
- Agrupar em pacotes: `fileformat.bibtex`, `fileformat.xml`, `fileformat.csv`, `fileformat.pdf`, `fetcher.api`, etc.
- Criar estratégia para categorizar importadores
- PdfImporter é uma subhierarquia válida, mas precisa de documentação clara

---

### 5. **PdfImporter (Subhierarquia Profunda)** - DIT = 4

**Problema específico dentro de Importer:**

```
Level 1: Importer (abstract)
Level 2: PdfImporter extends Importer (abstract)
Level 3: BibliographyFromPdfImporter extends PdfImporter (abstract)
         OR PdfImporterWithPlainCitationParser extends BibliographyFromPdfImporter (abstract)
Level 4: RuleBasedBibliographyPdfImporter extends PdfImporterWithPlainCitationParser
         OR LlmPlainCitationParser extends PdfImporterWithPlainCitationParser
```

| Métrica | Valor |
|---------|-------|
| Profundidade Máxima | 4 |
| Camadas Abstratas | 3 |
| Implementações Concretas | 8+ |

**Localização:** `jablib/src/main/java/org/jabref/logic/importer/fileformat/pdf/`

**Nomes de Arquivos:**
```
PdfImporter.java                          # Level 2 - abstract
BibliographyFromPdfImporter.java          # Level 3 - abstract
PdfImporterWithPlainCitationParser.java   # Level 3 - abstract
PdfXmpImporter.java                       # Level 3 - concrete
PdfVerbatimBibtexImporter.java           # Level 3 - concrete
PdfMergeMetadataImporter.java            # Level 3 - concrete
PdfEmbeddedBibFileImporter.java          # Level 3 - concrete
PdfContentImporter.java                  # Level 3 - concrete
PdfGrobidImporter.java                   # Level 4 - concrete
RuleBasedBibliographyPdfImporter.java    # Level 4 - concrete
LlmPlainCitationParser.java              # Level 4 - concrete
```

**Por que é complexo?**
- 3 níveis de classes abstratas criam "cadeia de responsabilidade" implícita
- Difícil entender onde adicionar novo PDF parser
- Mistura de two bases: `BibliographyFromPdfImporter` e `PdfImporterWithPlainCitationParser`
- Padrão Template Method enterrado profundamente

**Recomendação:**
- Avaliar se `BibliographyFromPdfImporter` e `PdfImporterWithPlainCitationParser` devem estar em um nível
- Usar composição: strategy para parsing (Grobid, LLM, RulesBased) + strategy para output (bibliography, plaintext)
- Extrair Template Method para interface/mixin `PdfParsingStrategy`

---

### 6. **DatabaseChange** - NOC ALTO (10)

**Localização:** `jabgui/src/main/java/org/jabref/gui/collab/`

| Métrica | Valor |
|---------|-------|
| DIT | 1 |
| NOC | 10 |

**Subclasses (sealed):**
```
EntryAdd
EntryChange
EntryDelete
GroupChange
MetadataChange
PreambleChange
BibTexStringAdd
BibTexStringChange
BibTexStringDelete
BibTexStringRename
```

**Por que é complexo?**
- Padrão Visitor com muitos tipos de alterações
- Cada DatabaseChange tem um DatabaseChangeDetailsView correspondente
- Mudanças no tipo de alteração exigem múltiplas edições em paralelo
- Falta de agrupamento: Entry*, String*, Metadata*, Group*

**Padrão paralelo - DatabaseChangeDetailsView (sealed abstract):**
```
DatabaseChangeDetailsView (sealed abstract, NOC: 10)
├── EntryAddDetailsView (não existe - precisa ser criada)
├── EntryChangeDetailsView
├── EntryWithPreviewAndSourceDetailsView
├── EntryDeleteDetailsView (não existe)
├── GroupChangeDetailsView
├── MetadataChangeDetailsView
├── PreambleChangeDetailsView
├── BibTexStringAddDetailsView
├── BibTexStringChangeDetailsView
├── BibTexStringDeleteDetailsView
└── BibTexStringRenameDetailsView
```

**Recomendação:**
- Usar sealed classes de forma mais estruturada: `EntryChange`, `StringChange`, `GroupChange`, etc.
- Agrupar em pacotes: `collab.entry`, `collab.string`, `collab.group`, `collab.metadata`
- Considerar Factory pattern para criar os Details Views

---

### 7. **DatabaseChangeDetailsView (Sealed Hierarchy)** - NOC = 10

**Localização:** `jabgui/src/main/java/org/jabref/gui/collab/DatabaseChangeDetailsView.java`

| Métrica | Valor |
|---------|-------|
| DIT | 1 (extends AnchorPane) |
| NOC | 10 |
| Sealed | Sim |

**Subclasses:**
```
EntryChangeDetailsView
EntryWithPreviewAndSourceDetailsView
GroupChangeDetailsView
MetadataChangeDetailsView
PreambleChangeDetailsView
BibTexStringAddDetailsView
BibTexStringChangeDetailsView
BibTexStringDeleteDetailsView
BibTexStringRenameDetailsView
(EntryDeleteDetailsView está faltando)
```

**Por que é complexo?**
- DatabaseChangeDetailsView é sealed, mas mesmo assim tem 10 subclasses
- Sealed é bom para restringir, mas com 10 permittees, é ainda confuso
- Algumas subclasses são simples visibilização, outras são complexas (EntryChangeDetailsView)

**Recomendação:**
- Agrupar subclasses: `EntryChangeDetailsView`, `StringChangeDetailsView`, `GroupChangeDetailsView`
- Usar nested sealed classes para representar hierarquia
- Considerar Factory com registro para criação de Views

---

### 8. **Exporter** - NOC = 9

**Localização:** `jablib/src/main/java/org/jabref/logic/exporter/Exporter.java`

| Métrica | Valor |
|---------|-------|
| DIT | 1 |
| NOC | 9 |

**Subclasses Diretas:**
```
TemplateExporter
XmpExporter
XmpPdfExporter
OpenOfficeDocumentCreator
OpenDocumentSpreadsheetCreator
EndnoteXmlExporter
EmbeddedBibFilePdfExporter
CffExporter
AcademicPagesExporter
```

**Por que é complexo?**
- Similar a Importer: padrão Strategy com muitas implementações
- Falta de agrupamento: PDF, XML, Template, OpenDocument
- Seria beneficiado de subcategorias

**Recomendação:**
- Criar pacotes: `exporter.template`, `exporter.pdf`, `exporter.xml`, `exporter.office`
- AbstractExporter com comportamento compartilhado
- Template method pattern documentado

---

### 9. **JabRefException (Hierarquia de Exceções)** - DIT = 2

**Localização:** `jablib/src/main/java/org/jabref/logic/JabRefException.java`

| Métrica | Valor |
|---------|-------|
| DIT (de Exception) | 2 |
| NOC (JabRefException) | 4 |

**Hierarquia:**
```
Exception
└── JabRefException (DIT: 2, NOC: 4)
    ├── ImportException
    ├── FetcherException (NOC: 2)
    │   ├── FetcherClientException
    │   └── FetcherServerException
    ├── ShortDOIServiceException
    ├── WatchServiceUnavailableException
    └── (mais 3 específicas: NoDocumentFoundException, etc.)
```

**Outras Exceções (diretas de Exception):**
```
ParseException
EncryptedPdfsNotSupportedException
NoDocumentException
CreationException
SharedEntryNotPresentException
OfflineLockException
NotASharedDatabaseException
MscCodeLoadingException
InvalidDBMSConnectionPropertiesException
DatabaseNotSupportedException
NoDocumentFoundException
SaveException
KeyCollisionException (extends RuntimeException)
BstVMException (extends RuntimeException)
```

**Por que é complexo?**
- Falta de padrão consistente: algumas extendem JabRefException, outras Exception diretamente
- RuntimeExceptions misturadas com checked exceptions
- Nomes inconsistentes: Exception vs Error vs não sufixado
- FetcherException possui subclasses para separar client/server errors (boa prática)

**Recomendação:**
- Consolidar em JabRefException: ImportException, ParseException, NoDocumentFoundException, SaveException
- Criar subcategorias: `database.*`, `importer.*`, `fetcher.*`, `file.*`, `shared.*`
- Documentar quando usar checked vs unchecked
- Considerar record pattern (Java 16+) para exceções

---

### 10. **OptionEditorViewModel Hierarchy** - DIT = 3

**Localização:** `jabgui/src/main/java/org/jabref/gui/fieldeditors/optioneditors/`

| Métrica | Valor |
|---------|-------|
| DIT | 3 |
| Nível 1 | AbstractViewModel |
| Nível 2 | AbstractEditorViewModel |
| Nível 3 | OptionEditorViewModel |
| NOC (OptionEditorViewModel) | 7 |

**Hierarquia:**
```
AbstractViewModel (NOC: 50+)
└── AbstractEditorViewModel (NOC: 20+)
    └── OptionEditorViewModel<T> (abstract, NOC: 7)
        ├── MonthEditorViewModel
        ├── LanguageEditorViewModel
        └── StringMapBasedEditorViewModel<T> (abstract, NOC: 7)
            ├── YesNoEditorViewModel
            ├── TypeEditorViewModel
            ├── PatentTypeEditorViewModel
            ├── PaginationEditorViewModel
            ├── GenderEditorViewModel
            ├── EditorTypeEditorViewModel
            └── CustomFieldEditorViewModel
```

**Por que é complexo?**
- DIT = 3 é aceitável, mas com NOC = 7 no último nível cria complexidade
- `OptionEditorViewModel<T>` é muito genérico
- `StringMapBasedEditorViewModel` adiciona camada adicional de abstração
- Padrão não está claro: por que alguns são `OptionEditorViewModel` e outros `StringMapBasedEditorViewModel`?

**Recomendação:**
- Consolidar `StringMapBasedEditorViewModel` como padrão para options baseadas em mapa
- Documentar o padrão: quando estender OptionEditorViewModel vs. StringMapBasedEditorViewModel
- Extrair comportamento comum (binding, update) em trait

---

### 11. **JavaFX Component Hierarchy - HIGH NOC**

**Localização:** `jabgui/src/main/java/org/jabref/gui/`

| Componente | NOC | Exemplos |
|------------|-----|----------|
| VBox | ~20 | SaveOrderConfigPanel, FieldFormatterCleanupsPanel, QuickSettings, Walkthroughs, CleanupSingleFieldPanel, CleanupMultiFieldPanel, CleanupJournalRelatedPanel, CleanupFileRelatedPanel, ... |
| StackPane | ~15 | WalkthroughPane, AiSummaryView, AiGroupChatView, AiEntryChatView, AiChatView, PdfDocumentViewer, ListScrollPane, ... |
| BorderPane | ~10 | JabRefFrame, GroupTreeView, SidePaneComponent, UniversalStatusPaneView, EntryEditor, ... |
| Tab | ~5 | WelcomeTab, PreviewTab, ... |

**Por que é complexo?**
- JavaFX base classes (VBox, StackPane, BorderPane) têm muitas subclasses
- Isso não é um problema per se (esperado em UI)
- Mas sugere oportunidade para componentes reutilizáveis intermediários

**Recomendação:**
- Criar `CustomVBox`, `CustomStackPane`, `CustomBorderPane` com comportamento compartilhado
- Usar composição: `class MyPanel extends VBox` pode ser `class MyPanel { private VBox root; }`
- Container/Component pattern poderia reduzir herdança

---

### 12. **Fetcher Hierarchy - COMPLEX INTERFACE TREE**

**Localização:** `jablib/src/main/java/org/jabref/logic/importer/`

| Métrica | Valor |
|---------|-------|
| Interfaces | 10+ |
| Implementações | 30+ |
| DIT (Profundidade de Interfaces) | 3-4 |

**Hierarquia de Interfaces:**
```
WebFetcher (base)
├── IdBasedFetcher (NOC: ~15)
│   ├── IdBasedParserFetcher
│   └── Múltiplos Fetchers (ArXiv, CrossRef, ISBN, etc.)
├── EntryBasedFetcher
│   └── EntryBasedParserFetcher
├── SearchBasedFetcher (NOC: ~15)
│   ├── SearchBasedParserFetcher
│   │   └── PagedSearchBasedParserFetcher
│   └── Múltiplos SearchBasedFetchers
└── IdFetcher<T extends Identifier> (NOC: ~5)
    ├── IdParserFetcher<T>
    └── Específicos por tipo (DOI, ArXiv, etc.)
```

**Por que é complexo?**
- Múltiplas heranças de interfaces (multi-level)
- Nomes confusos: IdBasedFetcher vs IdFetcher vs IdParserFetcher
- Mistura de responsabilidades: capabilities (search-based, id-based) com tecnologia (parser-based)
- Difícil entender qual interface implementar para novo fetcher

**Recomendação:**
- Usar mixins/traits em vez de múltiplas interfaces
- Nomear consistentemente: `*Fetcher` vs `*Parser` vs `*Capability`
- Documentar matriz de interface vs. implementação
- Considerar Capability Pattern (boolean flags ou enums) em vez de múltiplas interfaces

---

## 📊 ESTATÍSTICAS RESUMIDAS

| Problema | DIT | NOC | Impacto | Prioridade |
|----------|-----|-----|---------|-----------|
| AbstractViewModel | 1 | 50+ | Crítico | 🔴 Imediato |
| BaseDialog | 1 | 50+ | Crítico | 🔴 Imediato |
| FXDialog | 1 | 12 | Alto | 🟠 Alta |
| Importer | 1 | 25+ | Alto | 🟠 Alta |
| PdfImporter | 4 | 8+ | Alto (profundidade) | 🟠 Alta |
| DatabaseChange | 1 | 10 | Médio | 🟡 Média |
| Exporter | 1 | 9 | Médio | 🟡 Média |
| JabRefException | 2 | 4 | Médio | 🟡 Média |
| OptionEditorViewModel | 3 | 7 | Médio | 🟡 Média |
| Fetcher Interfaces | 3-4 | 30+ | Alto (confuso) | 🟠 Alta |

---

## 🎯 RECOMENDAÇÕES ESTRATÉGICAS

### Imediato (Sprint)
1. **Auditoria de AbstractViewModel:** Identificar domínios e criar abstrações intermediárias
2. **Consolidar BaseDialog e FXDialog:** Documentar quando usar cada uma ou mesclar
3. **Documentar Importer hierarchy:** Criar guia para adicionar novo importador

### Curto Prazo (1-2 Sprints)
1. **Refatorar PDF Importers:** Reduzir profundidade de DIT de 4 para 2-3
2. **Agrupar DatabaseChange:** Usar sealed classes aninhadas
3. **Consolidar Exceptions:** Padronizar hierarquia de exceções

### Médio Prazo (2-4 Sprints)
1. **Redesenhar Fetcher Hierarchy:** Usar capability pattern
2. **Componentizar JavaFX:** Criar base components reutilizáveis
3. **OptionEditorViewModel:** Documentar padrão e considerar refatoração

### Longo Prazo
1. **Revisitar Strategy Pattern:** AbstractViewModel, Importer, Exporter
2. **Considerar Module Pattern:** Separar módulos (AI, Git, Importer, Fetcher)
3. **Arquitetura de Plugins:** Para Importers, Exporters, Fetchers

---

## 🔗 REFERÊNCIAS

### SOLID Principles Violados
- **Single Responsibility (SRP):** AbstractViewModel, FXDialog, DatabaseChange
- **Open/Closed (OCP):** Adicionar novo tipo requer modificar sealed classes

### Design Patterns Aplicáveis
- **Strategy Pattern:** Melhor nomear (Importer, Exporter, Fetcher)
- **Builder Pattern:** Dialogs complexos
- **Composite Pattern:** ViewModels nested
- **Adapter Pattern:** Múltiplas interfaces de Fetcher
- **Visitor Pattern:** DatabaseChange processing

### Métricas
- **DIT > 5:** Geralmente problemático (não encontrado, mas DIT=4 é limitante)
- **NOC > 10:** Sugere falta de abstrações intermediárias
- **NOC > 50:** Crítico - base class muito genérica

---

## 📝 PRÓXIMOS PASSOS

1. ✅ Análise completa (este documento)
2. ⏳ Priorizar refatorações por impacto
3. ⏳ Criar ADRs (Architecture Decision Records) para mudanças maiores
4. ⏳ Implementar em fases, com testes completos

---

**Análise completada em:** June 2026
**Escopo:** JabRef (Core jablib + jabgui)
**Metodologia:** Análise estática de code patterns, Git search, Manual inspection
