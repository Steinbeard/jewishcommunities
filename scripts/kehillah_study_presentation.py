"""Shared naming rules for a first Read and later interpretation courses."""


def suffix_lines(methods):
    custom = ["KehillahCurrentReadingSuffix = {", "\ttype = character",
              "\ttext = { trigger = { kehillah_current_reading_core_trigger = no } localization_key = kehillah_reading_suffix_none }",
              "\ttext = { trigger = { kehillah_current_first_read_trigger = yes } localization_key = kehillah_reading_suffix_fundamentals }"]
    custom += [f"\ttext = {{ trigger = {{ kehillah_reading_current_method = {number} }} localization_key = kehillah_reading_suffix_{method} }}"
               for method, (number, _) in methods.items()]
    custom += ["\ttext = { fallback = yes localization_key = kehillah_reading_suffix_none }", "}"]
    # Existing short names are Peshat, Midrash, Sod, etc., without the family label.
    loc = [f' kehillah_reading_suffix_{method}:0 " ($kehillah_reading_plain_{number * 10 + 1}$ [GetPlayer.Custom(\'KehillahStudyTargetRoman\')])"'
           for method, (number, _) in methods.items()]
    loc += [' kehillah_reading_suffix_fundamentals:0 " (Fundamentals)"',
            ' kehillah_reading_suffix_none:0 ""']
    return custom, loc
