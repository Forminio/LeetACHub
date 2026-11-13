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
    public ListNode sortList(ListNode head) {
        Map<ListNode,Integer> map=new HashMap<>();
        ListNode cur=head,res=new ListNode(0);
        while(cur!=null){
            ListNode tmp=cur.next;
            cur.next=null;
            map.put(cur,cur.val);
            cur=tmp;
        }
        List<Map.Entry<ListNode, Integer>> list = new ArrayList<>(map.entrySet());
        
        // 根据值进行排序
        Collections.sort(list, new Comparator<Map.Entry<ListNode, Integer>>() {
            public int compare(Map.Entry<ListNode, Integer> o1, Map.Entry<ListNode, Integer> o2) {
                return o1.getValue().compareTo(o2.getValue()); // 升序排序
                // 如果要降序排序，则 return o2.getValue().compareTo(o1.getValue());
            }
        });

        cur=res;
        for (Map.Entry<ListNode, Integer> entry : list) {
            cur.next=entry.getKey();
            cur=cur.next;
        }
        return res.next;
    }
}
