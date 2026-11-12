/*
// Definition for a Node.
class Node {
    public int val;
    public Node next;

    public Node() {}

    public Node(int _val) {
        val = _val;
    }

    public Node(int _val, Node _next) {
        val = _val;
        next = _next;
    }
};
*/

class Solution {
    public Node insert(Node head, int insertVal) {
        if (head == null) {
            head = new Node(insertVal);
            head.next = head;
            return head;
        }
        Node res = head, max = head;
        while ((head.next.val < insertVal || head.val > insertVal) && head.next != res) {
            if (max.val <= head.next.val)
                max = head.next;
            head = head.next;
        }
        Node min = max.next;
        if (insertVal >= max.val || insertVal <= min.val)
            head = max;
        Node temp = head.next;
        head.next = new Node(insertVal, temp);
        return res;
    }
}
