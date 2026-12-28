LESSON = {
    "problem": "You get a list of words. Put words that are made of the same letters into the same group, and return the groups.",
    "example": "words = [\"eat\", \"tea\", \"tan\", \"ate\", \"nat\"]\nAnswer: [[\"eat\", \"tea\", \"ate\"], [\"tan\", \"nat\"]]",
    "hints": [
        "How can you tell that two words belong together?",
        "Can you turn every word into a label that is identical for all words in its group?",
        "Sort the letters of each word and use that as a dictionary key.",
    ],
    "slow": "Compare each word with every group found so far, letter by letter. The work grows quickly as the list gets longer.",
    "insight": "Give every word a fingerprint: its letters in alphabetical order. \"eat\", \"tea\" and \"ate\" all become \"aet\", so a dictionary groups them by itself.",
    "time": "O(n × k log k) for n words of length k, because each word is sorted once. Counting 26 letters as the fingerprint instead gives O(n × k).",
    "memory": "O(n × k): every word is stored in a group.",
    "pattern": "Group items by a shared key in a hash map.",
    "spot": "You need to collect items that are \"the same\" in some way. Ask what that sameness looks like as a key.",
    "related": ["is-anagram", "top-k-elements-in-list", "valid-sudoku"],
}

ARGS = [["eat", "tea", "tan", "ate", "nat"]]
EXPECT = [["eat", "tea", "ate"], ["tan", "nat"]]
VIEW = {"ptr": {"words": ["i"]}}


class Solution:
    def groupAnagrams(self, words):
        groups = {}
        say("Start with an empty dictionary: fingerprint → list of words.")
        for i, word in enumerate(words):
            key = "".join(sorted(word))
            say(f"Sort the letters of \"{word}\" to get its fingerprint, \"{key}\".")
            if key not in groups:
                groups[key] = []
                say(f"No group for \"{key}\" yet, so start one.")
            groups[key].append(word)
            say(f"Add \"{word}\" to the \"{key}\" group.")
        say("Every word is filed. The groups are the answer.")
        return list(groups.values())
