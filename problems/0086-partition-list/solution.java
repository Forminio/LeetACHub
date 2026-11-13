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
    public ListNode[] splitListToParts(ListNode head, int k) {
        ListNode[] res = new ListNode[k];
        int count = 0, pos = 0;
        ListNode cur = head;
        while (cur != null) {
            count++;
            cur = cur.next;
        }
        int offest = 0, len = 1;
        if (count > k) {
            offest = count % k;
            len = count / k;
        }
        cur = head;
        while (cur != null) {
            int part=offest != 0?len + 1:len;
            ListNode tmp=new ListNode(0);
            ListNode partNode=tmp;
            for (int i = 0; i < part&&cur!=null; i++,cur = cur.next,tmp=tmp.next) {
                tmp.next=new ListNode(cur.val);
            }
            tmp.next=null;
            res[pos++] = partNode.next;
            if(offest!=0)
            offest--;
        }
        return res;
    }
}
