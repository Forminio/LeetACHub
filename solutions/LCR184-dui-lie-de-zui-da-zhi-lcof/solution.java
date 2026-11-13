class MaxQueue {
    Queue<Integer> queue;
    Deque<Integer> deque;
    public MaxQueue() {
    queue=new LinkedList<>();
    deque=new LinkedList<>();
    }
    
    public int max_value() {
    return !deque.isEmpty()?deque.peekFirst():-1;
    }
    
    public void push_back(int value) {
    queue.add(value);
        while(!deque.isEmpty()&&deque.peekLast()<value)deque.removeLast();
        deque.addLast(value);
    }
    
    public int pop_front() {
        if(queue.isEmpty())
            return -1;
if(queue.peek().equals(deque.peekFirst()))
    deque.removeFirst();
        return queue.poll();
    }
}

/**
 * Your MaxQueue object will be instantiated and called as such:
 * MaxQueue obj = new MaxQueue();
 * int param_1 = obj.max_value();
 * obj.push_back(value);
 * int param_3 = obj.pop_front();
 */
