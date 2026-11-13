class Solution {
    public int halfQuestions(int[] questions) {
        int[] cnts=new int[1001];
        int r=questions.length/2,res=0;
        for(int i:questions){
            cnts[i]++;
        }
        Arrays.sort(cnts);
        for(int i=cnts.length-1;i>0;i--){
            if(cnts[i]!=0){
                r-=cnts[i];
                res++;
                if(r<=0)
                return res;
            }
        }
        return res;
    }
}
