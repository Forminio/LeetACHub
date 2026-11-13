class Solution {
    public int reinitializePermutation(int n) {
        int[] arr = new int[n];
        int count = 1;

        for (int i = 0; i < n; i++)
            arr[i] = i;

        while(true){
            int temp = count;
            for (int a = 0; a < n; a++) {
                int i = arr[a];
                arr[a] = (i % 2 == 0) ? i / 2 : (n / 2 + (i - 1) / 2);
            }
            for (int i = 0; i < n - 1; i++) {
                if (arr[i] > arr[i + 1]) {
                    count++;
                    break;
                }
            }
            if (temp == count) {
                return count;
            }
        }
    }
}
