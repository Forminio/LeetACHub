class Solution {
    public List<List<Integer>> minimumAbsDifference(int[] arr) {
        int max = 0;
        for (int i : arr) {
            max = Math.max(max, Math.abs(i));
        }
        int[] cnts=new int[2*max+1];
        for (int i : arr) {
            cnts[i + max]++;
        }
        int min = Integer.MAX_VALUE, tmp = 0;
        boolean flag = true;
        List<List<Integer>> res = new ArrayList<>();
        for (int i = 0; i < cnts.length; i++) {
            if (cnts[i] != 0) {
                if (flag) {
                    tmp = i;
                    flag = false;
                    continue;
                }
                if (i - tmp < min) {
                    min = i - tmp;
                    res.clear();
                    List<Integer> list = new ArrayList<>();
                    list.add(tmp - max);
                    list.add(i - max);
                    res.add(list);
                } else if (i - tmp == min) {
                    List<Integer> list = new ArrayList<>();
                    list.add(tmp - max);
                    list.add(i - max);
                    res.add(list);
                }
                tmp = i;
            }
        }
        return res;
    }
}
