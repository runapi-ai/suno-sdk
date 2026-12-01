package ai.runapi.suno.types;

import com.fasterxml.jackson.annotation.JsonCreator;

/** Model slug for create mashup operations. */
public final class CreateMashupModel extends SunoValue {
  /** suno-v6 model slug. */
  public static final CreateMashupModel SUNO_V6 = new CreateMashupModel("suno-v6");
  /** suno-v6-mini model slug. */
  public static final CreateMashupModel SUNO_V6_MINI = new CreateMashupModel("suno-v6-mini");
  /** suno-v6-wild model slug. */
  public static final CreateMashupModel SUNO_V6_WILD = new CreateMashupModel("suno-v6-wild");

  /** Creates a model value from a literal model slug. */
  @JsonCreator
  public CreateMashupModel(String value) {
    super(value);
  }
}
