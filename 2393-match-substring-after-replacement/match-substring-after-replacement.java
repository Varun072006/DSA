import java.util.*;
class Solution {
    public boolean matchReplacement(String s, String sub, char[][] mappings) {
        Map<Character, Set<Character>> allowed = new HashMap<>();
        for (char[] pair : mappings) {
            char oldChar = pair[0];
            char newChar = pair[1];
            allowed.computeIfAbsent(oldChar, k -> new HashSet<>()).add(newChar);
        }

        int n = s.length();
        int m = sub.length();
        for (int i = 0; i <= n - m; i++) {
            boolean match = true;
            for (int j = 0; j < m; j++) {
                char a = sub.charAt(j);
                char b = s.charAt(i + j);

                if (a != b && !allowed.getOrDefault(a, Collections.emptySet()).contains(b)) {
                    match = false;
                    break;
                }
            }
            if (match) {
                return true;
            }
        }
        return false;
    }
}