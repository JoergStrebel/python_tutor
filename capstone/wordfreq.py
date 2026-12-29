"""Capstone -- a word frequency tool.

Read ../CAPSTONE.md for the full specification, then fill in the stubs below.
There is no solutions file: the tests in test_capstone.py ARE the spec.

Build it one function at a time, top to bottom. Each is testable before the
next one exists:

    pytest capstone/ -k normalise
    pytest capstone/ -k count_words
    ...
"""

import string
import sys
from pathlib import Path  # noqa: F401 -- you will need this for load_text/main


def normalise(text: str) -> list:
    """Turn raw text into a list of lowercase words with no edge punctuation.

    normalise("The cat, the CAT!")  -> ["the", "cat", "the", "cat"]
    normalise("--- ...")            -> []
    normalise("")                   -> []

    Only the ENDS of each word are stripped, so "don't" keeps its apostrophe.
    `string.punctuation` is a string of every punctuation character, and
    str.strip() accepts them all at once.

    Steps 4 and 8.
    """
    list_return = []
    for word in text.split():
        item = word.strip(string.punctuation).lower()
        if item:
            list_return.append(item)
    return list_return

def count_words(words :list) -> dict:
    """Count how often each word appears. Step 6's counting idiom, unchanged."""
    dict_words = {} # dictionary string : count
    for word in words:
        dict_words[word] = dict_words.get(word, 0) + 1
    return dict_words


def top_n(counts: dict, n: int) -> list:
    """Return the n most common (word, count) pairs, most frequent first.

    Ties are broken alphabetically, so the result is always predictable:

        top_n({"b": 2, "a": 2, "c": 1}, 2)  -> [("a", 2), ("b", 2)]

    Hint: a `key` function returning a TUPLE sorts by the first element, then
    by the second. A minus sign turns a numeric sort round.

    Step 8.
    """
    return sorted(counts.items(), key=lambda tup: (-tup[1], tup[0]), reverse= False)[:n]


def load_text(path: str) -> str:
    """Return the contents of the file, or "" if it does not exist.

    A missing file is a normal outcome here, not a crash.

    Step 9.
    """
    if not path:
        return ""

    try:
        path = Path(path)
        return path.read_text()
    except FileNotFoundError as err:
        return ""


class Report:
    """The result of analysing one file. Step 10. The class receives the results of the analysis and creates a formatted output.

    Report("a.txt", {"the": 2, "cat": 1})
        .total_words()     -> 3
        .distinct_words()  -> 2
        .format(5)         -> "a.txt: 3 words, 2 distinct\\n1. the 2\\n2. cat 1"
        repr(...)          -> "Report(source='a.txt', distinct=2)"
    """

    def __init__(self, source: str, counts: dict):
        self.source =  source
        self.counts = counts

    def total_words(self):
        return sum(self.counts.values())

    def distinct_words(self):
        return len(self.counts.keys())

    def format(self, n=5) -> str:
        """Return the whole report as one string, lines joined by "\\n".

        First line:  "<source>: <total> words, <distinct> distinct"
        Then one line per word:  "<position>. <word> <count>"

        There is no trailing newline, and a report with no words is just the
        first line.
        """
        str_result=f"{self.source}: {self.total_words()} words, {self.distinct_words()} distinct"
        for item in list(enumerate(self.counts.items(),start=1))[:n]:
            str_result += "\n"
            str_result += f"{item[0]}. {item[1][0]} {item[1][1]}"
        return str_result

    def __repr__(self):
        return f"Report(source='{self.source}', distinct={self.distinct_words()})"


def main(argv):
    """Turn command-line arguments into the string that should be printed.

    argv is the argument list WITHOUT the program name.

        []                     -> "usage: python3 wordfreq.py <path> [count]"
        ["missing.txt"]        -> "missing.txt: file not found"
        ["sample.txt"]         -> the report, top 5
        ["sample.txt", "3"]    -> the report, top 3
        ["sample.txt", "abc"]  -> the report, top 5 (unparseable count -> default)

    Returning the text instead of printing it is what makes this testable.

    Watch out: load_text() gives "" for a missing file AND for an empty one, so
    it cannot tell you which happened. Path(path).exists() can -- an empty file
    still gets a report.

    Steps 2, 7 and 9.
    """
    if not argv:
        return "usage: python3 wordfreq.py <path> [count]"

    path = argv[0]

    try:
        limit = int(argv[1])
    except IndexError:
        limit = 5
    except ValueError:
        limit = 5
    if not Path(path).exists():
        return f"{path}: file not found"

    freq_list=count_words(normalise(load_text(path)))
    list_of_tuples = top_n(freq_list,len(freq_list))
    result_dict = {k:v for k,v in list_of_tuples}

    return Report(path,result_dict).format(limit)

if __name__ == "__main__":
    # This block runs only when the file is executed directly, never when it is
    # imported -- which is why the tests can import this module safely.
    # sys.argv[0] is the script name, so [1:] drops it.
    print(main(sys.argv[1:]))
