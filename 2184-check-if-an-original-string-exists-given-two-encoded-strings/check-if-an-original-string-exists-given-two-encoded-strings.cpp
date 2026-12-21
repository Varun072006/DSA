class Solution {
    static const int OFFSET = 1000;
    string a, b;
    int n, m;
    vector<vector<vector<signed char>>> memo;

    bool dfs(int i, int j, int diff) {
        if (i == n && j == m) return diff == 0;
        signed char &res = memo[i][j][diff + OFFSET];
        if (res != -1) return res;

        bool ok = false;
        if (i < n && isdigit(a[i])) {
            int num = 0;
            for (int k = i; k < n && isdigit(a[k]) && k < i + 3 && !ok; k++) {
                num = num * 10 + (a[k] - '0');
                ok = dfs(k + 1, j, diff + num);
            }
        } else if (j < m && isdigit(b[j])) {
            int num = 0;
            for (int k = j; k < m && isdigit(b[k]) && k < j + 3 && !ok; k++) {
                num = num * 10 + (b[k] - '0');
                ok = dfs(i, k + 1, diff - num);
            }
        } else if (diff > 0) {
            if (j < m) ok = dfs(i, j + 1, diff - 1);
        } else if (diff < 0) { 
            if (i < n) ok = dfs(i + 1, j, diff + 1);
        } else {
            if (i < n && j < m && a[i] == b[j]) ok = dfs(i + 1, j + 1, 0);
        }
        return res = ok;
    }

public:
    bool possiblyEquals(string s1, string s2) {
        a = s1; b = s2;
        n = a.size(); m = b.size();
        memo.assign(n + 1, vector<vector<signed char>>(m + 1, vector<signed char>(2 * OFFSET + 1, -1)));
        return dfs(0, 0, 0);
    }
};