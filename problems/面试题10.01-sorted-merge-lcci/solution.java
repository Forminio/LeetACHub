class Solution {
    public void merge(int[] A, int m, int[] B, int n) {
        if(m==0){
        System.arraycopy(B, 0, A, 0, B.length);
        return;
        }
        int i=m-1,j=n-1,k=A.length-1;
        while(i>=0&&j>=0){
            if(A[i]>B[j]){
            A[k--]=A[i--];
            }
            else
            A[k--]=B[j--];
        }
        while(j>=0){
            A[j]=B[j--];
        }
    }
}
