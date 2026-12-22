class Solution {
    public int totalFruit(int[] fruits) {
        int[] hash = new int[100001];
        int res = 0, left = 0, right = 0, count = 0;
        while (right < fruits.length) {
            if (hash[fruits[right]] == 0)
                count++;
            hash[fruits[right]]++;
            while (count > 2) {
                hash[fruits[left]]--;
                if (hash[fruits[left++]] == 0)
                    count--;
            }
            res = Math.max(res, ++right - left);
        }
        return res;
    }
}
