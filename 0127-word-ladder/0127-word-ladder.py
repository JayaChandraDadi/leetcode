from collections import deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        wordlist = set(wordList)
        q = deque()
        q.append((beginWord,0))
        while(q):
            word,steps = q.popleft()
            if word==endWord:
                return steps+1
            for i in range(len(word)):
                for j in range(26):
                    new_word = word[:i] + chr(ord('a') + j) + word[i+1:]
                    if new_word in wordlist:
                        q.append((new_word,steps+1))
                        wordlist.remove(new_word)
        return 0