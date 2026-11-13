/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode(int x) { val = x; }
 * }
 */
class Solution {
    public ListNode reverseList(ListNode head) {
        if(head ==null)
        return null;
        if(head.next == null)
        return head;
        ListNode cur=head;
        ListNode next=null;
        ListNode listNode=new ListNode(0);
        listNode=null;
        while(cur!=null){
            next=cur.next;
            cur.next=listNode;
            listNode=cur;
            cur=next;
        }
        
        return listNode;
    }
}
