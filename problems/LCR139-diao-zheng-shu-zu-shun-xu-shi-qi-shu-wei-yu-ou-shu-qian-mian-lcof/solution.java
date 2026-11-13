class Solution {
    public int[] trainingPlan(int[] actions) {
        int i=0,j=actions.length-1,temp;
        while(i<j){
            while(i<j&&actions[i]%2==1)i++;
            while(i<j&&actions[j]%2==0)j--;
            temp=actions[i];
            actions[i]=actions[j];
            actions[j]=temp;
            
        }
        return actions;
    }
}
