/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode(int x) { val = x; }
 * }
 */
class Solution {
    public int[] reversePrint(ListNode head) {
        int length=0;
        Stack<Integer> stack=new Stack<>();
        ListNode cur=head;
        while(cur!=null){
            length++;
            cur=cur.next;
        }
        int[] arr=new int[length];
        for(int i=0;i<length;i++){
            arr[length-i-1]=head.val;
            head=head.next;
        }
        return arr;
    }
}
