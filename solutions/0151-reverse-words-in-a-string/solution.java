class Solution {
    public String reverseWords(String s) {
        int i = 0, j = 0;
        char ch[]=s.toCharArray();
        StringBuffer sb = new StringBuffer();
        List<String> strs = new ArrayList<>();
        while (i < ch.length && j < ch.length) {
            while (i < ch.length && ch[i] == ' ') {
                i++;
            }
            j = i;
            while (j < ch.length && ch[j] != ' ') {
                sb.append(ch[j]);
                j++;
            }
            i = j + 1;
            if (sb.length() > 0)
                strs.add(sb.toString());
            sb.setLength(0);
        }
        i = 0;
        j = strs.size() - 1;
        while (i < j) {
            String tmp = strs.get(i);
            strs.set(i++, strs.get(j));
            strs.set(j--, tmp);
        }
        return strs.stream().collect(Collectors.joining(" "));
    }
}
