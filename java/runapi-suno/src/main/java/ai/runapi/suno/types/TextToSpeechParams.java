package ai.runapi.suno.types;

import java.util.LinkedHashMap;
import java.util.Map;

/** Parameters for spoken audio generation. */
public final class TextToSpeechParams {
  private final String model;
  private final Boolean customMode;
  private final String prompt;
  private final String script;
  private final String tone;
  private final Integer variety;
  private final String vocalGender;
  private final Boolean backgroundMusic;
  private final String callbackUrl;

  private TextToSpeechParams(Builder builder) {
    this.model = builder.model;
    this.customMode = builder.customMode;
    this.prompt = builder.prompt;
    this.script = builder.script;
    this.tone = builder.tone;
    this.variety = builder.variety;
    this.vocalGender = builder.vocalGender;
    this.backgroundMusic = builder.backgroundMusic;
    this.callbackUrl = builder.callbackUrl;
  }

  public static Builder builder() { return new Builder(); }

  public String action() { return "suno/text-to-speech"; }

  public Map<String, Object> toMap() {
    Map<String, Object> raw = new LinkedHashMap<String, Object>();
    raw.put("model", SunoParamUtils.wireValue(model));
    raw.put("custom_mode", SunoParamUtils.wireValue(customMode));
    raw.put("prompt", SunoParamUtils.wireValue(prompt));
    raw.put("script", SunoParamUtils.wireValue(script));
    raw.put("tone", SunoParamUtils.wireValue(tone));
    raw.put("variety", SunoParamUtils.wireValue(variety));
    raw.put("vocal_gender", SunoParamUtils.wireValue(vocalGender));
    raw.put("background_music", SunoParamUtils.wireValue(backgroundMusic));
    raw.put("callback_url", SunoParamUtils.wireValue(callbackUrl));
    return SunoParamUtils.compact(raw);
  }

  public static final class Builder {
    private String model;
    private Boolean customMode;
    private String prompt;
    private String script;
    private String tone;
    private Integer variety;
    private String vocalGender;
    private Boolean backgroundMusic;
    private String callbackUrl;

    private Builder() {}

    public Builder model(String value) { this.model = value; return this; }
    public Builder customMode(Boolean value) { this.customMode = value; return this; }
    public Builder prompt(String value) { this.prompt = value; return this; }
    public Builder script(String value) { this.script = value; return this; }
    public Builder tone(String value) { this.tone = value; return this; }
    public Builder variety(Integer value) { this.variety = value; return this; }
    public Builder vocalGender(String value) { this.vocalGender = value; return this; }
    public Builder backgroundMusic(Boolean value) { this.backgroundMusic = value; return this; }
    public Builder callbackUrl(String value) { this.callbackUrl = value; return this; }

    public TextToSpeechParams build() { return new TextToSpeechParams(this); }
  }
}
