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
    public ListNode swapPairs(ListNode head) {
        if(head==null||head.next==null)
        return head;
        ListNode res=new ListNode(0,head),prev=res;
        while(head!=null&&head.next!=null){
            ListNode temp=head.next.next;
            head.next.next=head;
            prev.next=head.next;
            head.next=temp;
            prev=head;
            head=temp;
        }
        return res.next;
    }
}
