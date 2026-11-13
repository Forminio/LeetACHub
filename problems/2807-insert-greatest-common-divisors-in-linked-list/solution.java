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
    public ListNode insertGreatestCommonDivisors(ListNode head) {
        ListNode res=head;
        while(head.next!=null){
            ListNode newNode=new ListNode(gcd(head.val,head.next.val));
            ListNode temp=head.next;
            head.next=newNode;
            newNode.next=temp;
            head=temp;
        }
        return res;
    }
    public int gcd(int a,int b){
        if(b==0)
        return a;
        return gcd(b,a%b);
    }
}
