LESSON = {
    "problem": "Turn a list of words into one single string, then turn that string back into exactly the same list. The words may contain any character.",
    "example": "words = [\"hi\", \"a#b\"]\nencode → \"2#hi3#a#b\"\ndecode → [\"hi\", \"a#b\"]",
    "hints": [
        "Why is joining the words with a comma not safe?",
        "If any character can appear inside a word, what else could tell you where a word ends?",
        "Write each word's length, then a marker such as #, then the word itself.",
    ],
    "slow": "Join the words with a separator. It breaks as soon as a word contains that separator.",
    "insight": "Say how long each word is before writing it. The reader takes the number up to the first #, then reads exactly that many characters, whatever they are.",
    "time": "O(n), where n is the total number of characters.",
    "memory": "O(n) for the combined string and the decoded list.",
    "pattern": "Length-prefix encoding.",
    "spot": "You must pack several pieces together and separate them again without ambiguity.",
    "related": ["is-palindrome", "anagram-groups", "validate-parentheses"],
}

INPUT = "[\"hi\", \"a#b\"]"
EXPECT = ["hi", "a#b"]
VIEW = {"ptr": {"s": ["i", "j"], "words": []}, "win": {"s": ["i", "j"]}}


def run(solution):
    return solution.decode(solution.encode(["hi", "a#b"]))


class Solution:
    def encode(self, words):
        s = ""
        for word in words:
            s += str(len(word)) + "#" + word
            say(f"Encode \"{word}\": write its length {len(word)}, then #, then the word.")
        return s

    def decode(self, s):
        words = []
        i = 0
        say("Now decode. i marks where the next piece starts.")
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            say(f"Read up to the first #. The number there is {length}, so the next word is {length} characters long.")
            words.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length
            say(f"Take exactly {length} characters: \"{words[-1]}\". Any # inside them is just part of the word.")
        say("We reached the end of the string, and the list is rebuilt.")
        return words
