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
    public ListNode mergeNodes(ListNode head) {
        ListNode tmp=head,cur=head.next;
        while (cur.next!= null) {
            if(cur.val!=0){
                tmp.val+=cur.val;
            }else {
                tmp=tmp.next;
                tmp.val=0;
            }
            cur=cur.next;
        }
        tmp.next=null;
        return head;
    }
}
