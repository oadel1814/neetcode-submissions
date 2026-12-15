class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)
    def decode(self, t: str) -> List[str]:
        decoded = []
        i = 0

        while i < len(t):
            j = i
            while t[j] != "#":
                j += 1
            length = int(t[i:j])

            start = j + 1
            end = start + length
            decoded.append(t[start:end])

            i = end

        return decoded