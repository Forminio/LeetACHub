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
    public void reorderList(ListNode head) {
        ListNode pre=null,cur=head,mid=null;
        int len=0;
        while(cur!=null){
            len++;
            cur=cur.next;
        }
        cur=head;
        len=len%2==0?len/2:len/2+1;
        while(len!=1){
            len--;
            cur=cur.next;
        }
        mid=cur.next;
        cur.next=null;
        cur=mid;
        while(cur!=null){
            ListNode tmp=cur.next;
            cur.next=pre;
            pre=cur;
            cur=tmp;
        }
        cur=head;
        while(cur!=null&&pre!=null){
            ListNode tmp1=cur.next;
            ListNode tmp2=pre.next;
            cur.next=pre;
            cur=tmp1;
            pre.next=tmp1;
            pre=tmp2; 
        }
    }
}
