/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public ListNode rotateRight(ListNode head, int k) {
        if(head==null||head.next==null||k==0)
        return head;
        ListNode cur=head,right=null;
        int len=0;
        while(cur!=null){
            if(cur.next==null)
            right=cur;
            cur=cur.next;
            len++;
        }
        int count=len-k%len-1;
        if(count!=len-1){
            cur=head;
            while(count!=0){
                cur=cur.next;
                count--;
            }
            ListNode res=cur.next;
            cur.next=null;
            right.next=head;
            return res;
        }
        return head;
    }
}
