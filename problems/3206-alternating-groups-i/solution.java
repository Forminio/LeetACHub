class Solution {
    public int numberOfAlternatingGroups(int[] colors) {
        int index=0,res=0;
        while(index<colors.length){
            int left=index==0?colors.length-1:index-1;
            int right=index==colors.length-1?0:index+1;
            if(colors[left]!=colors[index++]&&colors[left]==colors[right])
            res++;
        }
        return res;
    }
}
