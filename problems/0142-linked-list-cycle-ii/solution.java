public class Solution {
    public ListNode detectCycle(ListNode head) {
        if(head==null||head.next==null)
        return null;
        ListNode slow=head,fast=head;
        do{
            slow=slow.next;
            fast=fast.next==null?null:fast.next.next;
            if(fast==null)
            return null;
        }while(slow!=fast);
        ListNode cur=head;
        while(cur!=slow){
            cur=cur.next;
            slow=slow.next;
        }
        return cur;
    }
}
