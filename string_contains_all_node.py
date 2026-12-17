class StringContainsAllNode:
    """Check if an input string contains all of multiple substrings."""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "input_string": ("STRING", {
                    "forceInput": True,
                    "tooltip": "The string to search within"
                }),
                "expected_strings": ("STRING", {
                    "multiline": True,
                    "default": "",
                    "placeholder": "Enter expected substrings (one per line)",
                    "tooltip": "Enter expected substrings to check (one per line). Returns true only if ALL are found."
                }),
                "match_case": ("BOOLEAN", {
                    "default": False,
                    "label_on": "enabled",
                    "label_off": "disabled",
                    "tooltip": "Whether the search should be case-sensitive"
                })
            }
        }

    RETURN_TYPES = ("BOOLEAN", "STRING", "STRING")
    RETURN_NAMES = ("all_found", "matched_strings", "missing_strings")
    FUNCTION = "contains_all"
    CATEGORY = "utils/StringEssentials"

    def contains_all(self, input_string, expected_strings, match_case):
        # Parse expected substrings, one per line
        expected_list = []
        for line in expected_strings.splitlines():
            line = line.strip()
            if line:
                expected_list.append(line)

        if not expected_list:
            return (False, "", "")

        # Prepare strings for comparison
        search_string = input_string if match_case else input_string.lower()

        # Check each expected substring
        matched = []
        missing = []
        for expected in expected_list:
            check_expected = expected if match_case else expected.lower()
            if check_expected in search_string:
                matched.append(expected)
            else:
                missing.append(expected)

        all_found = not missing
        return (all_found, "\n".join(matched), "\n".join(missing))
