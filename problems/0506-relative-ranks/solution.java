class Solution {
    public String[] findRelativeRanks(int[] score) {
        int max=0;
        for(int i:score){
            if(max<i)
            max=i;
        }
        int[] nums=new int[max+1];
        int j=1,count=score.length;
        for(int i:score){
            nums[i]=j++;
        }
        String[] res=new String[score.length];
        for(int i=0;i<nums.length;i++){
            if(nums[i]!=0){
                if(count==1)
                res[nums[i]-1]="Gold Medal";
                else if(count==2)
                res[nums[i]-1]="Silver Medal";
                else if(count==3)
                res[nums[i]-1]="Bronze Medal";
                else
                res[nums[i]-1]=String.valueOf(count);
                count--;
            }
        }
        return res;
    }
}
