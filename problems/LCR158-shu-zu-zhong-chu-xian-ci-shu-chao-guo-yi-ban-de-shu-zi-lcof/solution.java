class Solution {
    public int inventoryManagement(int[] stock) {
        int x=stock[0],a=1;
        for(int i=1;i<stock.length;i++){
           if(a==0){
               x=stock[i];
               a++;
           }else if(x == stock[i]){
               a++;
           }else{
               a--;
           }
        }
        return x;
    }
}
