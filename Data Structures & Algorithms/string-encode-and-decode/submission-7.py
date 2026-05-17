escape_char = '\\'
unescape = lambda seg: seg.replace(2 * escape_char, escape_char)

escape_char = '\\'

class Solution:

    def encode(self, strs: List[str]) -> str:
        escaped = [seq.replace(escape_char, 2 * escape_char) for seq in strs]
        return str(len(strs)) + escape_char + escape_char.join(escaped)

    def decode(self, s: str) -> List[str]:
        sep = s.index(escape_char)
        n = int(s[:sep])
        if n == 0:
            return []
        s = s[sep + 1:]
        out = list()
        count = 0
        start = 0
        size = len(s)
        for i in range(size):
            if s[i] == escape_char:
                count += 1
            else:
                if count % 2 > 0:
                    out.append(unescape(s[start:i-1]))
                    start = i
                count = 0

        if count % 2 > 0:
            out.append(unescape(s[start:size-1]))
            out.append("")
        else:
            out.append(unescape(s[start:size]))
        return out