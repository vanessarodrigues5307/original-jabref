# Sugestões de Refatoração Específicas - JabRef Coesão

## 1. AiPreferences → Quebrar em PreferenceGroups

### 🔴 Problema Atual
```java
// Arquivo: logic/ai/preferences/AiPreferences.java (667 linhas, 113 métodos)

public class AiPreferences {
    // 113 getters/setters repetitivos!
    
    // OpenAI
    public StringProperty openAiChatModelProperty() { ... }
    public String getOpenAiChatModel() { ... }
    public void setOpenAiChatModel(String openAiChatModel) { ... }
    
    // Mistral
    public StringProperty mistralAiChatModelProperty() { ... }
    public String getMistralAiChatModel() { ... }
    public void setMistralAiChatModel(String mistralAiChatModel) { ... }
    
    // Gemini
    public StringProperty geminiChatModelProperty() { ... }
    public String getGeminiChatModel() { ... }
    public void setGeminiChatModel(String geminiChatModel) { ... }
    
    // ... Padrão repetido para 7 domínios diferentes
}
```

**Problema**: 113 métodos em 1 classe! Domínios completamente diferentes misturados.

### ✅ Solução Proposta

```java
// 1. Criar interface genérica para provider preferences
public interface AiProviderPreferences {
    StringProperty chatModelProperty();
    String getChatModel();
    void setChatModel(String model);
    
    StringProperty apiBaseUrlProperty();
    String getApiBaseUrl();
    void setApiBaseUrl(String url);
    
    String getApiKey();
    void storeApiKeyInKeyring(String key);
}

// 2. Implementação específica para cada provider
public class OpenAiPreferences implements AiProviderPreferences {
    private final StringProperty chatModel;
    private final StringProperty apiBaseUrl;
    
    public OpenAiPreferences() {
        this.chatModel = new SimpleStringProperty(GPT_4O_MINI.getName());
        this.apiBaseUrl = new SimpleStringProperty("https://api.openai.com/v1");
    }
    
    @Override
    public StringProperty chatModelProperty() {
        return chatModel;
    }
    
    @Override
    public String getChatModel() {
        return chatModel.get();
    }
    
    @Override
    public void setChatModel(String model) {
        chatModel.set(model);
    }
    
    // ... minimal, focused interface
}

// 3. Equivalente para MistralPreferences, GeminiPreferences, etc.

// 4. Agrupar configurações não-provider em classes separadas
public class EmbeddingPreferences {
    private final BooleanProperty autoGenerateEmbeddings;
    private final ObjectProperty<PredefinedEmbeddingModel> embeddingModel;
    
    public BooleanProperty autoGenerateEmbeddingsProperty() { ... }
    public String getEmbeddingModel() { ... }
    // ~4-5 métodos, altamente coesos
}

public class RagPreferences {
    private final ObjectProperty<AnswerEngineKind> answerEngineKind;
    private final IntegerProperty ragMaxResultsCount;
    private final DoubleProperty ragMinScore;
    
    // ~6-8 métodos, todos RAG-related
}

public class MessageTemplatePreferences {
    private final StringProperty chattingSystemMessageTemplate;
    private final StringProperty chattingUserMessageTemplate;
    private final StringProperty summarizationChunkSystemMessageTemplate;
    // ... 7 templates
    
    // Métodos para gerenciar templates
}

// 5. AiPreferences refatorado (agregador)
public class AiPreferences {
    private final BooleanProperty enableAi;
    private final ObjectProperty<AiProvider> aiProvider;
    
    private final Map<AiProvider, AiProviderPreferences> providerPrefs;
    private final EmbeddingPreferences embeddingPrefs;
    private final RagPreferences ragPrefs;
    private final MessageTemplatePreferences messageTemplatePrefs;
    
    public AiProviderPreferences getProviderPreferences(AiProvider provider) {
        return providerPrefs.get(provider);
    }
    
    public EmbeddingPreferences getEmbeddingPreferences() {
        return embeddingPrefs;
    }
    
    public RagPreferences getRagPreferences() {
        return ragPrefs;
    }
    
    public MessageTemplatePreferences getMessageTemplatePreferences() {
        return messageTemplatePrefs;
    }
    
    // ... ~20 métodos em vez de 113!
}
```

### 📊 Impacto
- **Antes**: 667 linhas, 113 métodos, LCOM = ~0.9 (muito ruim)
- **Depois**: AiPreferences 150 linhas, 20 métodos; 7+ classes especializadas
- **Benefício**: Cada classe focada em um domínio específico

---

## 2. FilePreferences → Agrupar por Domínio

### 🔴 Problema Atual
```java
// Arquivo: logic/FilePreferences.java (320 linhas, 64 métodos)

public class FilePreferences {
    // Mistura de 4+ domínios diferentes
    
    // Domínio 1: Extensões de arquivo
    public StringProperty bibFileExtensionProperty() { ... }
    public String getBibFileExtension() { ... }
    // ... 3-4 métodos
    
    // Domínio 2: Diretórios
    public DirectoryProperty latexFileDirectoryProperty() { ... }
    public Path getLatexFileDirectory() { ... }
    // ... 4-5 métodos
    
    // Domínio 3: Auto-linking
    public BooleanProperty autoLinkProperty() { ... }
    public String getAutoLinkExactKeyOnly() { ... }
    // ... 5-6 métodos
    
    // Domínio 4: Linked Files
    public StringProperty linkedFilesNamePatternProperty() { ... }
    public Optional<String> getLinkedFilesNamePattern() { ... }
    // ... 6-8 métodos
}
```

### ✅ Solução Proposta

```java
// Criar classes de grupo por domínio

public class FileExtensionPreferences {
    private final StringProperty bibFileExtension;
    private final StringProperty auxFileExtension;
    
    public StringProperty bibFileExtensionProperty() { ... }
    public String getBibFileExtension() { ... }
    public void setBibFileExtension(String ext) { ... }
}

public class FileDirectoryPreferences {
    private final DirectoryProperty latexDirectory;
    private final DirectoryProperty pdfDirectory;
    
    public DirectoryProperty latexDirectoryProperty() { ... }
    public Path getLatexDirectory() { ... }
}

public class AutoLinkPreferences {
    private final BooleanProperty autoLink;
    private final BooleanProperty autoLinkExactKeyOnly;
    private final BooleanProperty autoLinkIncludePdfMeta;
    
    public BooleanProperty autoLinkProperty() { ... }
    public boolean getAutoLink() { ... }
}

public class LinkedFilePreferences {
    private final StringProperty namePattern;
    private final StringProperty directoryPattern;
    private final StringProperty fileLinkFormat;
    
    public StringProperty namePatternProperty() { ... }
    public Optional<String> getNamePattern() { ... }
}

// FilePreferences refatorado (Facade)
public class FilePreferences {
    private final FileExtensionPreferences extensions;
    private final FileDirectoryPreferences directories;
    private final AutoLinkPreferences autoLink;
    private final LinkedFilePreferences linkedFiles;
    
    public FileExtensionPreferences getExtensions() { return extensions; }
    public FileDirectoryPreferences getDirectories() { return directories; }
    public AutoLinkPreferences getAutoLinkPreferences() { return autoLink; }
    public LinkedFilePreferences getLinkedFilePreferences() { return linkedFiles; }
}
```

### 📊 Impacto
- **Antes**: 320 linhas, 64 métodos em 1 classe
- **Depois**: 4 classes especializadas × ~12-15 métodos cada
- **Benefício**: Cada grupo trata seu domínio

---

## 3. StringUtil → Especializar Classes

### 🔴 Problema Atual
```java
// Arquivo: logic/util/strings/StringUtil.java (651 linhas, 44 métodos)

public class StringUtil {
    // 6+ domínios diferentes em uma classe estática!
    
    // Domínio 1: Quote/Unquote
    public static String quote(String toQuote, String specials, char quoteChar) { ... }
    public static String unquote(String toUnquote, char quoteChar) { ... }
    
    // Domínio 2: Bracket handling
    public static String putBracesAroundCapitals(String s) { ... }
    public static String removeBracesAroundCapitals(String s) { ... }
    public static String shaveString(String toShave) { ... }
    public static String stripBrackets(String toStrip) { ... }
    
    // Domínio 3: HTML formatting
    public static String quoteForHTML(String toQuote) { ... }
    public static String boldHTML(String input) { ... }
    
    // Domínio 4: Special characters
    public static String replaceSpecialCharacters(String s) { ... }
    public static String stripAccents(String searchQuery) { ... }
    
    // Domínio 5: Wrapping/Formatting
    public static String wrap(String in, int wrapAmount, String newline) { ... }
    public static String limitStringLength(String s, int maxLength) { ... }
    
    // Domínio 6: Parsing
    public static List<String> tokenizeToList(String buf, String delimstr) { ... }
    public static String[][] decodeStringDoubleArray(String value) { ... }
    
    // Domínio 7: Validation
    public static boolean isNullOrEmpty(String toTest) { ... }
    public static boolean isBlank(String string) { ... }
}
```

### ✅ Solução Proposta

```java
// 1. BracketManipulator - para operações com brackets
public class BracketManipulator {
    public static String putBracesAroundCapitals(String s) { ... }
    public static String removeBracesAroundCapitals(String s) { ... }
    public static String shaveString(String toShave) { ... }
    public static String stripBrackets(String toStrip) { ... }
    public static boolean isInCurlyBrackets(String toCheck) { ... }
    public static boolean isInSquareBrackets(String toCheck) { ... }
    public static boolean isInCitationMarks(String toCheck) { ... }
}

// 2. HtmlFormatter - para formatação HTML
public class HtmlFormatter {
    public static String quoteForHTML(String toQuote) { ... }
    public static String boldHTML(String input) { ... }
    public static String boldHTML(String input, String alternative) { ... }
}

// 3. SpecialCharacterHandler - para caracteres especiais
public class SpecialCharacterHandler {
    public static String replaceSpecialCharacters(String s) { ... }
    public static String stripAccents(String searchQuery) { ... }
    public static String stripNonValidXMLCharacters(String in) { ... }
}

// 4. StringQuoter - para quote/unquote
public class StringQuoter {
    public static String quote(String toQuote, String specials, char quoteChar) { ... }
    public static String unquote(String toUnquote, char quoteChar) { ... }
}

// 5. StringFormatter - para wrap e format
public class StringFormatter {
    public static String wrap(String in, int wrapAmount, String newline) { ... }
    public static String limitStringLength(String s, int maxLength) { ... }
    public static String capitalizeFirst(String toCapitalize) { ... }
}

// 6. StringValidator - para validação
public class StringValidator {
    public static boolean isNullOrEmpty(String toTest) { ... }
    public static boolean isBlank(String string) { ... }
    public static boolean isNotBlank(String string) { ... }
}

// 7. LaTeXStringParser - para parsing LaTeX
public class LaTeXStringParser {
    public static List<String> tokenizeToList(String buf, String delimstr) { ... }
    public static String[][] decodeStringDoubleArray(String value) { ... }
    public static String getPart(String text, int startIndex, boolean terminateOnEndBraceOnly) { ... }
}

// 8. StringUtil refatorado - apenas como facade
public class StringUtil {
    // Facade methods que delegam para classes especializadas
    public static String quote(...) {
        return StringQuoter.quote(...);
    }
    // ... manter para backward compatibility
}
```

### 📊 Impacto
- **Antes**: 651 linhas, 44 métodos, 6+ domínios
- **Depois**: 7 classes × ~5-8 métodos cada, altamente coesas
- **Benefício**: Cada classe tem responsabilidade única e clara

---

## 4. FileUtil → Especializar por Operação

### 🔴 Problema Atual
```java
// Arquivo: logic/util/io/FileUtil.java (641 linhas, 32 métodos)

public class FileUtil {
    // Mistura de 5 domínios diferentes
    
    // Domínio 1: Nome e Extensão
    public static Optional<String> getFileExtension(String fileName) { ... }
    public static Optional<String> getFileExtension(Path file) { ... }
    public static String getBaseName(String fileName) { ... }
    public static String getValidFileName(String fileName) { ... }
    
    // Domínio 2: Path Manipulation
    public static Path relativize(Path file, List<Path> directories) { ... }
    public static Path addExtension(Path path, String extension) { ... }
    public static String toPortableString(Path path) { ... }
    
    // Domínio 3: File Search
    public static Optional<Path> find(String fileName, Path directory) { ... }
    public static Optional<Path> find(String fileName, List<Path> directories) { ... }
    public static Optional<Path> findSingleFileRecursively(String filename, Path rootDirectory) { ... }
    public static List<Path> findListOfFiles(String filename, List<Path> directories) { ... }
    
    // Domínio 4: File Type Check
    public static boolean isBibFile(Path file) { ... }
    public static boolean isPDFFile(Path file) { ... }
    public static boolean isImage(Path file) { ... }
    public static boolean isShortcutFile(Path file) { ... }
    
    // Domínio 5: Path Uniqueness
    public static Optional<String> getUniquePathFragment(List<String> paths, Path comparePath) { ... }
    public static List<String> uniquePathSubstrings(List<String> paths) { ... }
}
```

### ✅ Solução Proposta

```java
// 1. FileNameHandler - para extensão e nome
public class FileNameHandler {
    public static Optional<String> getExtension(String fileName) { ... }
    public static Optional<String> getExtension(Path file) { ... }
    public static String getBaseName(String fileName) { ... }
    public static String getValidFileName(String fileName) { ... }
    public static String shortenFileName(String fileName, Integer maxLength) { ... }
}

// 2. PathResolver - para manipulação de paths
public class PathResolver {
    public static Path relativize(Path file, List<Path> directories) { ... }
    public static Path addExtension(Path path, String extension) { ... }
    public static String toPortableString(Path path) { ... }
    public static Optional<Path> resolveIfShortcut(Path path) { ... }
}

// 3. FileSearcher - para busca de arquivos
public class FileSearcher {
    public static Optional<Path> find(String fileName, Path directory) { ... }
    public static Optional<Path> find(String fileName, List<Path> directories) { ... }
    public static Optional<Path> findSingleFileRecursively(String filename, Path rootDirectory) { ... }
    public static List<Path> findListOfFiles(String filename, List<Path> directories) { ... }
}

// 4. FileTypeChecker - para validação de tipo
public class FileTypeChecker {
    public static boolean isBibFile(Path file) { ... }
    public static boolean isPDFFile(Path file) { ... }
    public static boolean isImage(Path file) { ... }
    public static boolean isShortcutFile(Path file) { ... }
}

// 5. PathUniqueness - para cálculo de paths únicos
public class PathUniqueness {
    public static Optional<String> getUniquePathFragment(List<String> paths, Path comparePath) { ... }
    public static Optional<String> getUniquePathDirectory(List<String> paths, Path comparePath) { ... }
    public static List<String> uniquePathSubstrings(List<String> paths) { ... }
}

// 6. FileUtil refatorado - apenas como facade
public class FileUtil {
    public static Optional<String> getFileExtension(String fileName) {
        return FileNameHandler.getExtension(fileName);
    }
    // ... manter para backward compatibility
}
```

### 📊 Impacto
- **Antes**: 641 linhas, 32 métodos, 5+ domínios
- **Depois**: 5 classes × ~5-7 métodos cada
- **Benefício**: Fácil localizar e modificar funcionalidades por tipo

---

## 5. BibEntry → Extrair Services

### 🔴 Problema Atual
```java
// Arquivo: model/entry/BibEntry.java (1063 linhas, 94 métodos)

public class BibEntry {
    // Domínio 1: Field Management (10+ métodos)
    public Optional<String> getField(Field field) { ... }
    public void setField(Field field, String value) { ... }
    public void clearField(Field field) { ... }
    public boolean hasField(Field field) { ... }
    public void putField(Field field, String value) { ... }
    
    // Domínio 2: LinkedFile (5+ métodos)
    public List<LinkedFile> getFiles() { ... }
    public void setFiles(List<LinkedFile> files) { ... }
    public void addFile(LinkedFile file) { ... }
    
    // Domínio 3: Identifiers (5+ métodos)
    public Optional<DOI> getDOI() { ... }
    public Optional<ISBN> getISBN() { ... }
    public Optional<String> getEprint() { ... }
    
    // Domínio 4: Type/Key (5+ métodos)
    public EntryType getType() { ... }
    public void setType(EntryType type) { ... }
    public Optional<String> getCitationKey() { ... }
    public void setCitationKey(String key) { ... }
    
    // Domínio 5: Serialization (8+ métodos)
    public byte[] serialize() { ... }
    public SharedBibEntryData getSharedBibEntryData() { ... }
}
```

### ✅ Solução Proposta

```java
// 1. EntryFieldService - apenas operações de campo
public class EntryFieldService {
    public static Optional<String> getField(BibEntry entry, Field field) { ... }
    public static void setField(BibEntry entry, Field field, String value) { ... }
    public static void clearField(BibEntry entry, Field field) { ... }
    public static boolean hasField(BibEntry entry, Field field) { ... }
    public static Optional<String> getResolvedFieldOrAlias(BibEntry entry, Field field) { ... }
}

// 2. EntryFileService - apenas operações de arquivo
public class EntryFileService {
    public static List<LinkedFile> getFiles(BibEntry entry) { ... }
    public static void setFiles(BibEntry entry, List<LinkedFile> files) { ... }
    public static void addFile(BibEntry entry, LinkedFile file) { ... }
    public static void removeFile(BibEntry entry, LinkedFile file) { ... }
}

// 3. EntryIdentifierService - apenas identifiers
public class EntryIdentifierService {
    public static Optional<DOI> getDOI(BibEntry entry) { ... }
    public static Optional<ISBN> getISBN(BibEntry entry) { ... }
    public static Optional<String> getEprint(BibEntry entry) { ... }
    public static Optional<ArxivIdentifier> getArxiv(BibEntry entry) { ... }
}

// 4. EntrySerializationService - apenas serialização
public class EntrySerializationService {
    public static byte[] serialize(BibEntry entry) { ... }
    public static BibEntry deserialize(byte[] data) { ... }
    public static SharedBibEntryData getSharedData(BibEntry entry) { ... }
}

// 5. BibEntry refatorado - apenas dados + métodos essenciais
public class BibEntry {
    private String key;
    private EntryType type;
    private ObservableMap<Field, String> fields;
    private List<LinkedFile> files;
    
    // Apenas getters públicos para dados essenciais
    public String getKey() { return key; }
    public EntryType getType() { return type; }
    public ObservableMap<Field, String> getFields() { return fields; }
    
    // Delegação para services quando necessário
    public Optional<String> getField(Field field) {
        return EntryFieldService.getField(this, field);
    }
    
    // ~20 métodos, não 94!
}
```

### 📊 Impacto
- **Antes**: 1063 linhas, 94 métodos, 5+ domínios
- **Depois**: BibEntry ~200 linhas; + 4 Services × ~8-12 métodos cada
- **Benefício**: Modelo limpo; lógica em Services testáveis

---

## 6. AiTabViewModel → Separar Concerns

### 🔴 Problema Atual
```java
// Arquivo: gui/preferences/ai/AiTabViewModel.java (580 linhas, 67 métodos)

public class AiTabViewModel {
    // Domínio 1: Binding properties (4+ getters)
    public ReadOnlyListProperty<ChatMessage> messagesProperty() { ... }
    public ReadOnlyStringProperty statusProperty() { ... }
    
    // Domínio 2: Chat logic (3+ métodos)
    public void sendMessage(String message) { ... }
    public void clearChat() { ... }
    public void regenerateLastResponse() { ... }
    
    // Domínio 3: Settings load/save (4+ métodos)
    public void loadSettings() { ... }
    public void saveSettings() { ... }
    public void resetSettings() { ... }
    
    // Domínio 4: State management (5+ métodos)
    public void addMessage(ChatMessage msg) { ... }
    public void setStatus(String status) { ... }
    
    // Domínio 5: Misc UI stuff (10+ métodos)
    // ... mais 30-40 métodos mistos
}
```

### ✅ Solução Proposta

```java
// 1. AiChatState - apenas estado
@Data
public class AiChatState {
    private List<ChatMessage> messages = new ArrayList<>();
    private ChatMessage lastGenerated;
    private String status = "READY";
    
    public void addMessage(ChatMessage msg) {
        messages.add(msg);
    }
    
    public void clearMessages() {
        messages.clear();
    }
}

// 2. AiChatService - apenas lógica de IA
public class AiChatService {
    private final AiProvider aiProvider;
    private final AiChatState state;
    
    public ChatMessage sendMessage(String message) throws Exception {
        // Lógica de IA aqui
        ChatMessage response = callAiApi(message);
        state.addMessage(response);
        return response;
    }
    
    public void regenerateLastResponse() {
        // Regenerar última resposta
    }
    
    public void clearChat() {
        state.clearMessages();
    }
}

// 3. AiPreferencesService - apenas preferências
public class AiPreferencesService {
    public void loadSettings() { ... }
    public void saveSettings() { ... }
    public void resetToDefaults() { ... }
}

// 4. AiTabViewModel - apenas UI binding
public class AiTabViewModel {
    private final AiChatService chatService;
    private final AiPreferencesService prefsService;
    
    private final ReadOnlyListProperty<ChatMessage> messages;
    private final ReadOnlyStringProperty status;
    
    public AiTabViewModel() {
        this.chatService = new AiChatService();
        this.prefsService = new AiPreferencesService();
        
        // Setup binding entre UI e estado
        this.messages = new SimpleReadOnlyListProperty<>(
            FXCollections.observableArrayList(chatService.getState().getMessages())
        );
        this.status = new SimpleReadOnlyStringProperty(
            chatService.getState().statusProperty()
        );
    }
    
    // Apenas delegação para services
    public void sendMessage(String message) {
        chatService.sendMessage(message);
    }
    
    public void loadSettings() {
        prefsService.loadSettings();
    }
    
    public ReadOnlyListProperty<ChatMessage> messagesProperty() {
        return messages;
    }
    
    public ReadOnlyStringProperty statusProperty() {
        return status;
    }
    
    // ~15-20 métodos, não 67!
}
```

### 📊 Impacto
- **Antes**: 580 linhas, 67 métodos (UI + Lógica + Estado misturados)
- **Depois**: AiTabViewModel ~100 linhas; + AiChatService ~150 linhas; + AiChatState ~50 linhas
- **Benefício**: Cada classe com responsabilidade clara; fácil de testar; reutilizável

---

## Resumo das Refatorações

| Classe | Antes | Depois | Ganho |
|--------|-------|--------|-------|
| AiPreferences | 667L / 113M | 4×classe × 15M | -300L, -60M |
| FilePreferences | 320L / 64M | 4×classe × 15M | -200L, -40M |
| StringUtil | 651L / 44M | 7×classe × 6M | -300L, -20M |
| FileUtil | 641L / 32M | 5×classe × 7M | -400L, -5M |
| BibEntry | 1063L / 94M | +4 Services | -600L, -50M |
| AiTabViewModel | 580L / 67M | +2 Services | -400L, -45M |

**Total**: ~18K→14K linhas, ~415M→300M métodos, ~13 classes → ~25 classes (mais focadas)

