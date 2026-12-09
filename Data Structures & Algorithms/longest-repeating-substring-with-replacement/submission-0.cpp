class Solution {
public:
    int characterReplacement(string s, int k) {
        int n = s.size();
        // want to find the window that has a character appears at most (length - k) times
        int ans = 0;
        unordered_set<char> charSet(s.begin(), s.end());
        for (char c : charSet) {
            int cnt = 0, l = 0;
            for (int r = 0; r < s.size(); r++) {
                if (s[r] == c) {
                    cnt++;
                }

                while((r - l + 1) - cnt > k) {
                    if (s[l] == c) cnt--;
                    l++;
                }

                ans = max(ans, r - l + 1);
            }
        }

        return ans;
    }
};
