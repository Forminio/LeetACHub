class Solution {
    public boolean canBeEqual(int[] target, int[] arr) {
        int max=0;
        for(int i:target){
            max=Math.max(i,max);
        }
        int[] cnts=new int[max+1];
        for(int i:target)
        cnts[i]++;
        for(int i:arr){
            if(i>max)
            return false;
            cnts[i]--;
        }
        for(int i:cnts){
            if(i!=0)
            return false;
        }
        return true;
    }
}
