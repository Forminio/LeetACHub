class Solution {
    public static boolean isPalindrome(String s) {
        int p = 0, q = s.length() - 1;
        while (p <= q){
            char a = s.charAt(p);
            char b = s.charAt(q);
            boolean check_a_small = a >= 97 && a <= 122;
            boolean check_a_big = a >= 65 && a <= 90;
            boolean check_a_num = a >= 48 && a <= 57;
            boolean check_b_small = b >= 97 && b <= 122;
            boolean check_b_big = b >= 65 && b <= 90;
            boolean check_b_num = b >= 48 && b <= 57;
            if(!(check_a_small || check_a_big || check_a_num)){
                p++;
                continue;
            }
            if(!(check_b_small || check_b_big || check_b_num)){
                q--;
                continue;
            }
            if(check_a_big){
                a = (char)(a+32);
            }
            if(check_b_big){
                b = (char)(b+32);
            }
            if(a != b) return false;
            p++;
            q--;
        }
        return true;
    }
}
