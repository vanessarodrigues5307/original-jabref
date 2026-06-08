# Resumo Rápido - Coesão (LCOM) JabRef

## Tabela Completa de Classes com Problemas

| # | Classe | Pacote | Linhas | Métodos | L/M | Nível | Tipo Problema |
|---|--------|--------|--------|---------|-----|-------|---------------|
| 1 | **AiPreferences** | `logic.ai.preferences` | 667 | 113 | 5.9 | 🔴 CRÍTICO | Sacola de getters/setters para múltiplos providers |
| 2 | **FilePreferences** | `logic` | 320 | 64 | 5.0 | 🔴 CRÍTICO | Sacola de file-related properties |
| 3 | **EntryEditorPreferences** | `gui.entryeditor` | 319 | 56 | 5.7 | 🔴 CRÍTICO | Mistura: fonte, cores, layout, campos |
| 4 | **MetaData** | `model.metadata` | 347 | 59 | 5.9 | 🔴 CRÍTICO | Mistura: groups, padrões, save actions, config |
| 5 | **BackgroundTask** | `logic.util` | 255 | 37 | 6.9 | 🔴 CRÍTICO | Mistura: callbacks, handlers, errors |
| 6 | **AiTabViewModel** | `gui.preferences.ai` | 580 | 67 | 8.7 | 🔴 CRÍTICO | Binding + Lógica IA + Chat State |
| 7 | **StringUtil** | `logic.util.strings` | 651 | 44 | 14.8 | 🟠 ALTO | 6+ domínios: quotes, brackets, HTML, parsing |
| 8 | **FileUtil** | `logic.util.io` | 641 | 32 | 20.0 | 🟠 ALTO | 5+ domínios: extensions, paths, search, types |
| 9 | **BibEntry** | `model.entry` | 1063 | 94 | 11.3 | 🟠 ALTO | Modelo cresceu: fields, files, IDs, serialization |
| 10 | **BibDatabase** | `model.database` | 583 | 56 | 10.4 | 🟠 ALTO | Mistura: entries, preamble, strings, encoding |
| 11 | **GeneralTabViewModel** | `gui.preferences.general` | 461 | 41 | 11.2 | 🟠 ALTO | Múltiplos domínios de preferências |
| 12 | **WebSearchTabViewModel** | `gui.preferences.web` | 345 | 34 | 10.1 | 🟠 ALTO | Múltiplos tipos de web search |
| 13 | **BindingsHelper** | `gui.util` | 394 | 34 | 11.6 | 🟠 ALTO | Sacola de binding utilities |
| 14 | **LinkedFileViewModel** | `gui.fieldeditors` | 471 | 35 | 13.5 | 🟠 ALTO | Múltiplos domínios de arquivo |
| 15 | **JabRefGuiPreferences** | `gui.preferences` | 1093 | 22 | 49.7 | 🟡 MODERADO | Arquivo grande |
| 16 | **ArXivFetcher** | `logic.importer.fetcher` | 647 | 18 | 35.9 | 🟡 MODERADO | Conversor + Fetcher misturados |
| 17 | **DBMSSynchronizer** | `logic.shared` | 360 | 18 | 20.0 | 🟡 MODERADO | Múltiplos tipos de sincronização |
| 18 | **IndexManager** | `logic.search.sqlbased` | 329 | 20 | 16.4 | 🟡 MODERADO | Create/Delete/Update indices |
| 19 | **JabRefDialogService** | `gui` | 507 | 32 | 15.8 | 🟡 MODERADO | Múltiplos tipos de diálogos |
| 20 | **ComplexSearchQuery** | `logic.importer.fetcher` | 288 | 23 | 12.5 | 🟡 MODERADO | Múltiplos filtros de busca |

---

## 🎯 Problemas Mais Críticos

### 🔴 DEVE SER CORRIGIDO AGORA

1. **AiPreferences** (113 métodos!)
   - Quebrar por provider: OpenAI, Mistral, Gemini, HuggingFace
   - Criar grupos: Embeddings, RAG, Templates

2. **FilePreferences** (64 métodos)
   - Agrupar por domínio: Extensions, Directories, Linking

3. **EntryEditorPreferences** (56 métodos)
   - Separar: Font, Colors, Layout, Fields

4. **MetaData** (59 métodos)
   - Criar: GroupMetaData, CitationKeyPatternMetaData, SaveActionsMetaData

---

## 📊 Estatísticas

### Por Módulo
| Módulo | # Classes | Méd. L/M | Pior Caso |
|--------|-----------|---------|-----------|
| logic/ | 12 | 12.5 | AiPreferences (5.9) |
| gui/ | 8 | 11.8 | AiTabViewModel (8.7) |

### Por Padrão
| Padrão | Quantidade | Exemplo |
|--------|-----------|---------|
| **Preferences** (getter/setter) | 4 | AiPreferences, FilePreferences |
| **Util classes** | 3 | StringUtil, FileUtil |
| **Models crescidos** | 3 | BibEntry, BibDatabase |
| **ViewModels** | 4 | AiTabViewModel, GeneralTabViewModel |
| **Services mistos** | 6 | DBMSSynchronizer, IndexManager |

---

## 🛠️ Soluções Rápidas

### Para Preference Classes
```java
// ❌ Antes (113 métodos em AiPreferences)
StringProperty openAiChatModelProperty() { ... }
String getOpenAiChatModel() { ... }
void setOpenAiChatModel(String) { ... }
StringProperty mistralAiChatModelProperty() { ... }
// ... repetido 40+ vezes

// ✅ Depois (usar Map + genéricos)
class AiPreferenceGroup {
    private Map<String, StringProperty> properties;
    StringProperty getProperty(String key) { ... }
    String get(String key) { ... }
    void set(String key, String value) { ... }
}
```

### Para Util Classes
```java
// ❌ Antes (44 métodos em StringUtil)
StringUtil.quote()
StringUtil.putBracesAroundCapitals()
StringUtil.boldHTML()

// ✅ Depois (especializar classes)
class BracketManipulator { putBracesAroundCapitals() }
class HtmlFormatter { boldHTML() }
class StringQuoter { quote() }
```

### Para Models Crescidos
```java
// ❌ Antes (94 métodos em BibEntry)
class BibEntry {
    String getField() { ... }
    List<LinkedFile> getFiles() { ... }
    DOI getDOI() { ... }
}

// ✅ Depois (extrair Services)
class EntryFieldService {
    String getField(BibEntry, Field) { ... }
}
class EntryFileService {
    List<LinkedFile> getFiles(BibEntry) { ... }
}
```

### Para ViewModels
```java
// ❌ Antes (UI + Lógica + Estado tudo junto)
class AiTabViewModel {
    void sendMessage() { ... } // Lógica
    void loadSettings() { ... } // Lógica
    Observable<List<Message>> messagesProperty() { ... } // UI
    void updateDisplay() { ... } // State
}

// ✅ Depois (separar concerns)
class AiTabViewModel { // Apenas binding
    ReadOnlyListProperty<Message> messages;
}
class AiChatService { // Lógica
    void sendMessage() { ... }
}
class AiChatState { // Estado
    List<Message> messages;
}
```

---

## 📋 Prioridades de Refatoração

### Semana 1 (CRÍTICO)
- [ ] AiPreferences: quebrar em 4+ classes
- [ ] FilePreferences: agrupar por domínio

### Semana 2-3 (ALTO)
- [ ] StringUtil: especializar (BracketManipulator, HtmlFormatter, etc)
- [ ] FileUtil: criar PathResolver, FileTypeChecker

### Semana 4+ (MODERADO)
- [ ] ViewModels: separar binding + lógica + estado
- [ ] BibEntry: criar Services especializados

---

## ✅ Verificação Pós-Refatoração

Para cada classe refatorada:
- [ ] Testes unitários passam
- [ ] Testes de integração passam
- [ ] Não há regressões
- [ ] LCOM reduzido
- [ ] Número de métodos reduzido
- [ ] Coesão melhorada (métodos agrupam-se por campos usados)
- [ ] Reutilização de código aumentada
- [ ] Documentação atualizada

---

## 📚 Referências Técnicas

### LCOM (Lack of Cohesion of Methods)
```
Quanto maior o LCOM, menor a coesão.

LCOM = (P - Q) / (1) se P > Q, else 0

Onde:
- P = número de pares de métodos que NÃO compartilham campos
- Q = número de pares de métodos que SIM compartilham campos

Interpretação:
- LCOM < 0.3: Alta coesão ✅
- LCOM 0.3-0.5: Coesão aceitável
- LCOM > 0.5: Baixa coesão ❌ DEVE SER REFATORADO
```

### Lines Per Method (L/M)
```
L/M = Linhas Totais / Número de Métodos

Interpretação:
- L/M > 20: Indica muitos métodos pequenos (sacola?)
- L/M 10-20: Típico de classes bem-projetadas
- L/M < 5: Muitos getters/setters (Properties pattern)
```

### Tamanho Máximo de Classe
```
Recomendação: < 200 linhas de código (excluindo comentários)

Neste projeto:
- Máximo: 2110 linhas (JabRefCliPreferences)
- Mediana: ~500 linhas
- Alvo: < 300 linhas
```

---

## 🔗 Documentos Relacionados

1. **COHESION_ANALYSIS.md** - Análise detalhada
2. **AGENTS.md** - Políticas do projeto
3. **docs/code-howtos/** - Guias de desenvolvimento

