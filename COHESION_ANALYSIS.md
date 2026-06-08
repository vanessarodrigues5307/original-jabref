# Análise de Coesão (LCOM) - Repositório JabRef

**Data**: 2026-06-06  
**Escopo**: `jablib/` e `jabgui/`  
**Objetivo**: Identificar classes com BAIXA COESÃO (LCOM alto)

---

## 📊 Resumo Executivo

Foram identificadas **20+ classes com BAIXA COESÃO** distribuídas entre os módulos principais. As principais características de classes com problemas:

| Métrica | Descrição |
|---------|-----------|
| **Linhas** | 250-2110 |
| **Métodos Públicos** | 18-113 |
| **Padrão** | Linhas/Método < 15 para classes "sacola" |

---

## 🔴 TOP 20 CLASSES COM PROBLEMAS DE COESÃO

### NÍVEL CRÍTICO (Linhas/Método < 7)

#### 1. **AiPreferences** ⚠️
```
📁 Caminho: org.jabref.logic.ai.preferences.AiPreferences
📏 Linhas: 667
🔧 Métodos Públicos: 113
📐 Linhas/Método: 5.9
```

**Problema**: Sacola de properties getter/setter para 4 provedores de IA diferentes

**Campos Agrupáveis**:
- Configuração de Provider: `enableAi`, `aiProvider`
- Chat Models: `openAiChatModel`, `mistralAiChatModel`, `geminiChatModel`, `huggingFaceChatModel`
- API URLs: `openAiApiBaseUrl`, `mistralAiApiBaseUrl`, `geminiApiBaseUrl`, `huggingFaceApiBaseUrl`
- Embeddings: `embeddingModel`, `autoGenerateEmbeddings`
- RAG: `ragMaxResultsCount`, `ragMinScore`, `answerEngineKind`
- Templates: `chattingSystemMessageTemplate`, `summarizationChunkSystemMessageTemplate`, etc (7 templates)

**Classe Sugerida Quebra**:
```
AiPreferences
├── OpenAiPreferences (model + url + chat model)
├── MistralPreferences
├── GeminiPreferences  
├── HuggingFacePreferences
├── EmbeddingPreferences
├── RagPreferences
└── MessageTemplatePreferences
```

---

#### 2. **FilePreferences**
```
📁 Caminho: org.jabref.logic.FilePreferences
📏 Linhas: 320
🔧 Métodos Públicos: 64
📐 Linhas/Método: 5.0
```

**Problema**: CRÍTICO - Mais crítico que AiPreferences! Muitos getters/setters triviais

**Campos**: file extensions, file dirs, auto-linking, linked files behavior

---

#### 3. **EntryEditorPreferences**
```
📁 Caminho: org.jabref.gui.entryeditor.EntryEditorPreferences
📏 Linhas: 319
🔧 Métodos Públicos: 56
📐 Linhas/Método: 5.7
```

**Problema**: Mistura de domínios - fonte, cores, layout, seleção de campos

---

#### 4. **MetaData**
```
📁 Caminho: org.jabref.model.metadata.MetaData
📏 Linhas: 347
🔧 Métodos Públicos: 59
📐 Linhas/Método: 5.9
```

**Problema**: Mistura de 4 domínios distintos

**Grupos Não-Coesos**:
1. **Métodos de Grupo**: `getGroups()`, `setGroups()`, `getGroupTreeRoot()`
2. **Métodos de Padrões de Chave**: `getCitationKeyPattern()`, `getDefaultCitationKeyPattern()`
3. **Métodos de Save Actions**: `getSaveActions()`, `setSaveActions()`
4. **Métodos de Config DB**: `getDatabaseType()`, `getVersion()`, `getEncoding()`

**Possível Quebra**:
```
MetaData
├── GroupMetaData
├── CitationKeyPatternMetaData
├── SaveActionsMetaData
└── DatabaseConfigMetaData
```

---

#### 5. **BackgroundTask**
```
📁 Caminho: org.jabref.logic.util.BackgroundTask
📏 Linhas: 255
🔧 Métodos Públicos: 37
📐 Linhas/Método: 6.9
```

**Problema**: Mistura de callbacks, error handlers, event handlers

---

#### 6. **AiTabViewModel**
```
📁 Caminho: org.jabref.gui.preferences.ai.AiTabViewModel
📏 Linhas: 580
🔧 Métodos Públicos: 67
📐 Linhas/Método: 8.7
```

**Problema**: UI Binding + Lógica de IA + Gerenciamento de Estado de Chat

**Grupos**:
- Binding properties (readonlyProperty, objectProperty)
- Chat logic (sendMessage, clearChat, regenerateLastResponse)
- Settings (loadSettings, saveSettings)

---

### NÍVEL ALTO (Linhas/Método 7-15)

#### 7. **StringUtil**
```
📁 Caminho: org.jabref.logic.util.strings.StringUtil
📏 Linhas: 651
🔧 Métodos Públicos: 44
📐 Linhas/Método: 14.8
```

**Problema**: Típica "sacola de utilidades" com 6+ domínios diferentes

**Grupos de Métodos**:
1. **Quote/Unquote** (2): `quote()`, `unquote()`
2. **Bracket Handling** (5): `shaveString()`, `stripBrackets()`, `putBracesAroundCapitals()`, `removeBracesAroundCapitals()`
3. **Wrapping/Formatting** (3): `wrap()`, `addWrappedLine()`, `limitStringLength()`
4. **HTML** (3): `quoteForHTML()`, `boldHTML()` (2 overloads)
5. **Caracteres Especiais** (3): `replaceSpecialCharacters()`, `stripAccents()`, `stripNonValidXMLCharacters()`
6. **Parsing** (3): `tokenizeToList()`, `decodeStringDoubleArray()`, `splitText()`
7. **Validation** (4): `isNullOrEmpty()`, `isBlank()`, `isNotBlank()`, `intValueOf()`
8. **LaTeX** (3): `unifyLineBreaks()`, `getCorrectFileName()`, `getPart()`

**Possível Quebra**:
```
StringUtil
├── BracketManipulator
├── HtmlFormatter
├── SpecialCharacterHandler
├── LaTeXStringParser
├── StringValidator
└── StringFormatter (wrap, limit)
```

---

#### 8. **FileUtil**
```
📁 Caminho: org.jabref.logic.util.io.FileUtil
📏 Linhas: 641
🔧 Métodos Públicos: 32
📐 Linhas/Método: 20.0
```

**Problema**: Sacola de operações com arquivos - 5+ domínios

**Grupos de Métodos**:
1. **Extensão/Nome** (5): `getFileExtension()`, `getBaseName()`, `getValidFileName()`
2. **Path Manipulation** (4): `relativize()`, `toPortableString()`, `addExtension()`
3. **File Search** (5): `find()`, `findSingleFileRecursively()`, `findListOfFiles()`
4. **File Type Check** (4): `isBibFile()`, `isPDFFile()`, `isImage()`, `isShortcutFile()`
5. **Path Uniqueness** (3): `getUniquePathFragment()`, `uniquePathSubstrings()`
6. **Misc** (3): `copyFile()`, `detectBadFileName()`, `shortenFileName()`

**Possível Quebra**:
```
FileUtil
├── FileNameHandler (extension, basename)
├── PathResolver (relativize, find)
├── FileTypeChecker (isBib, isPDF, etc)
└── FileSearcher
```

---

#### 9. **BibEntry** (Modelo de Dados)
```
📁 Caminho: org.jabref.model.entry.BibEntry
📏 Linhas: 1063
🔧 Métodos Públicos: 94
📐 Linhas/Método: 11.3
```

**Problema**: Modelo CRESCEU DEMAIS com múltiplas responsabilidades

**Grupos de Métodos**:
1. **Field Management** (10+): `getField()`, `setField()`, `hasField()`, `putField()`
2. **LinkedFile** (5): `getFiles()`, `setFiles()`, `addFile()`
3. **Identifiers** (5): `getDOI()`, `getISBN()`, `getEprint()`
4. **Type/Entry Info** (5): `getType()`, `setType()`, `getCitationKey()`
5. **Serialization** (8): `serialize()`, `getSharedBibEntryData()`
6. **Equality/Clone** (5): `equals()`, `hashCode()`, `clone()`
7. **Authors** (3): `getAuthors()`, etc

**Sugestão**: Extrair em Services:
- `EntryFieldService` - operações com fields
- `EntryIdentifierService` - DOI, ISBN, etc
- `EntrySerializationService`

---

#### 10. **BibDatabase** (Modelo de Dados)
```
📁 Caminho: org.jabref.model.database.BibDatabase
📏 Linhas: 583
🔧 Métodos Públicos: 56
📐 Linhas/Método: 10.4
```

**Problema**: Database acumulou muitas responsabilidades

**Grupos**:
- Entries (5)
- Preamble (2)
- BibTeX Strings (4)
- Encoding/Format (2)
- Duplicates (2)

---

#### 11. **GeneralTabViewModel**
```
📁 Caminho: org.jabref.gui.preferences.general.GeneralTabViewModel
📏 Linhas: 461
🔧 Métodos Públicos: 41
📐 Linhas/Método: 11.2
```

**Problema**: Múltiplos domínios de preferências gerais (appearance, behavior, etc)

---

#### 12. **WebSearchTabViewModel**
```
📁 Caminho: org.jabref.gui.preferences.web.WebSearchTabViewModel
📏 Linhas: 345
🔧 Métodos Públicos: 34
📐 Linhas/Método: 10.1
```

**Problema**: Múltiplos tipos de web search

---

#### 13. **BindingsHelper**
```
📁 Caminho: org.jabref.gui.util.BindingsHelper
📏 Linhas: 394
🔧 Métodos Públicos: 34
📐 Linhas/Método: 11.6
```

**Problema**: Sacola de JavaFX binding utilities com diferentes padrões

---

#### 14. **LinkedFileViewModel**
```
📁 Caminho: org.jabref.gui.fieldeditors.LinkedFileViewModel
📏 Linhas: 471
🔧 Métodos Públicos: 35
📐 Linhas/Método: 13.5
```

**Problema**: Múltiplos domínios de arquivo vinculado

---

### NÍVEL MODERADO (Linhas/Método 15-25)

#### 15. **JabRefCliPreferences**
```
📁 Caminho: org.jabref.logic.preferences.JabRefCliPreferences
📏 Linhas: 2110
🔧 Métodos Públicos: 57
📐 Linhas/Método: 37.0
```

**Problema**: Arquivo MAIOR do repositório com múltiplos domínios

---

#### 16. **JabRefGuiPreferences**
```
📁 Caminho: org.jabref.gui.preferences.JabRefGuiPreferences
📏 Linhas: 1093
🔧 Métodos Públicos: 22
📐 Linhas/Método: 49.7
```

**Problema**: Preferências GUI grandes

---

#### 17. **ArXivFetcher**
```
📁 Caminho: org.jabref.logic.importer.fetcher.ArXivFetcher
📏 Linhas: 647
🔧 Métodos Públicos: 18
📐 Linhas/Método**: 35.9
```

**Problema**: Conversor + Fetcher misturados

---

#### 18. **DBMSSynchronizer**
```
📁 Caminho: org.jabref.logic.shared.DBMSSynchronizer
📏 Linhas: 360
🔧 Métodos Públicos: 18
📐 Linhas/Método: 20.0
```

**Problema**: Múltiplos tipos de sincronização

---

#### 19. **IndexManager**
```
📁 Caminho: org.jabref.logic.search.sqlbased.IndexManager
📏 Linhas: 329
🔧 Métodos Públicos: 20
📐 Linhas/Método: 16.4
```

**Problema**: Criar, deletar, atualizar índices - múltiplos domínios

---

#### 20. **JabRefDialogService**
```
📁 Caminho: org.jabref.gui.JabRefDialogService
📏 Linhas: 507
🔧 Métodos Públicos: 32
📐 Linhas/Método: 15.8
```

**Problema**: Diferentes tipos de diálogos (file, error, info, confirm) misturados

---

## 🎯 PADRÕES IDENTIFICADOS

### Padrão 1: Classes de Preferências - "Property Explosion"
**Característica**: Uma property por preferência com `getXxxProperty()`, `getXxx()`, `setXxx()`

**Afetadas**:
- AiPreferences (113 métodos!)
- FilePreferences (64 métodos)
- EntryEditorPreferences (56 métodos)

**Causa**: Padrão JavaFX que se repete para cada campo

**Solução Proposta**:
```java
// ❌ Antes
public StringProperty openAiChatModelProperty() { ... }
public String getOpenAiChatModel() { ... }
public void setOpenAiChatModel(String model) { ... }
public StringProperty mistralAiChatModelProperty() { ... }
public String getMistralAiChatModel() { ... }
// ... 100+ vezes

// ✅ Depois
public class AiProviderPreferences {
    private final Map<AiProvider, StringProperty> chatModels = new HashMap<>();
    public StringProperty chatModelProperty(AiProvider provider) { ... }
    public String getChatModel(AiProvider provider) { ... }
    public void setChatModel(AiProvider provider, String model) { ... }
}
```

---

### Padrão 2: Classes de Utilidade - "Dumping Ground"
**Característica**: Agrupam funções não relacionadas de transformação e validação

**Afetadas**:
- StringUtil (651 linhas, 44 métodos, 6+ domínios)
- FileUtil (641 linhas, 32 métodos, 5+ domínios)
- XMLUtil (106 linhas, 8 métodos - pequeno e coeso)
- URLUtil (142 linhas, 4 métodos - coeso)

**Causa**: Facilidade inicial de adicionar "mais um" método para "outro" tipo de transformação

**Solução Proposta**:
```java
// ❌ StringUtil com tudo
StringUtil.quote()
StringUtil.putBracesAroundCapitals()
StringUtil.replaceSpecialCharacters()
StringUtil.boldHTML()

// ✅ Classes especializadas
class BracketManipulator { putBracesAroundCapitals() }
class SpecialCharacterHandler { replaceSpecialCharacters() }
class HtmlFormatter { boldHTML() }
class StringValidator { isBlank() }
```

---

### Padrão 3: Modelos que Cresceram Demais
**Característica**: Começaram simples, acumularam muita lógica de negócio

**Afetadas**:
- BibEntry (1063 linhas, 94 métodos)
- BibDatabase (583 linhas, 56 métodos)
- MetaData (347 linhas, 59 métodos)

**Causa**: Pressão para "tudo estar no modelo"

**Solução Proposta**:
```java
// ❌ BibEntry com tudo
class BibEntry {
    String getField() { ... }
    List<LinkedFile> getFiles() { ... }
    String getDOI() { ... }
    byte[] serialize() { ... }
}

// ✅ Separar em Services
class EntryFieldService { String getField(BibEntry, Field) }
class EntryFileService { List<LinkedFile> getFiles(BibEntry) }
class EntryIdentifierService { String getDOI(BibEntry) }
class EntrySerializationService { byte[] serialize(BibEntry) }
```

---

### Padrão 4: ViewModels com Múltiplos Domínios
**Característica**: Mistura Binding + Lógica + Estado

**Afetadas**:
- AiTabViewModel (580 linhas, 67 métodos)
- GeneralTabViewModel (461 linhas, 41 métodos)
- WebSearchTabViewModel (345 linhas, 34 métodos)
- EntryEditorPreferences (319 linhas, 56 métodos)

**Causa**: Colocar UI + Business Logic + State management tudo no ViewModel

**Solução Proposta**:
```java
// ❌ Tudo no ViewModel
class AiTabViewModel {
    sendMessage() // Lógica de IA
    loadSettings() // Carregamento de preferências
    chatProperty() // UI Binding
    updateChatDisplay() // UI State
}

// ✅ Separar em camadas
class AiTabViewModel { // Apenas Binding
    readOnlyListProperty<ChatMessage> messages
}

class AiChatService { // Lógica
    sendMessage(String)
    regenerateLastResponse()
}

class AiChatState { // Estado
    List<ChatMessage> messages
    Message lastGenerated
}
```

---

## 📈 DISTRIBUIÇÃO POR SEVERIDADE

| Nível | Quantidade | Linhas/Método | Classes |
|-------|-----------|--------------|---------|
| 🔴 **CRÍTICO** | 6 | < 7 | AiPreferences, FilePreferences, EntryEditorPreferences, MetaData, BackgroundTask, AiTabViewModel |
| 🟠 **ALTO** | 8 | 7-15 | StringUtil, FileUtil, BibEntry, BibDatabase, GeneralTabViewModel, WebSearchTabViewModel, BindingsHelper, LinkedFileViewModel |
| 🟡 **MODERADO** | 6 | 15-25 | JabRefGuiPreferences, ArXivFetcher, DBMSSynchronizer, IndexManager, JabRefDialogService, ComplexSearchQuery |

---

## 🚀 PLANO DE REFATORAÇÃO PROPOSTO

### Fase 1 (P0 - CRÍTICO)
- [ ] **AiPreferences**: Quebrar em `*PreferencesGroup` para cada provider
- [ ] **FilePreferences**: Agrupar getters/setters por domínio

### Fase 2 (P1 - ALTO)
- [ ] **StringUtil**: Criar classes especializadas (BracketManipulator, HtmlFormatter, etc)
- [ ] **FileUtil**: Criar PathResolver, FileTypeChecker, FileSearcher
- [ ] **BibEntry**: Criar EntryFieldService, EntryIdentifierService

### Fase 3 (P2 - MODERADO)
- [ ] **ViewModels**: Separar Binding + Lógica + Estado
- [ ] **MetaData**: Quebrar em múltiplas classes de metadados

### Fase 4 (P3 - FUTURO)
- [ ] **JabRefGuiPreferences**: Revisar estrutura
- [ ] **BibDatabase**: Refatorar após BibEntry

---

## 📋 Checklist de Verificação

Para cada classe refatorada, verificar:
- [ ] Todos os testes passam
- [ ] Não há regressões em lógica
- [ ] LCOM reduzido (métodos agora agrupam-se em torno de campos compartilhados)
- [ ] Reutilização de código melhorada
- [ ] Documentação atualizada
- [ ] Interface pública simplificada

---

## 📚 Referências

- **LCOM (Lack of Cohesion of Methods)**: Métrica que mede quantos métodos compartilham campos
- **Single Responsibility Principle**: Cada classe deve ter uma única razão para mudar
- **Design Patterns**: Factory, Strategy, Builder, Service, etc.
