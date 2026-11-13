class Solution {
    public String frequencySort(String s) {
       Map<Character,Integer> map=new HashMap<Character,Integer>();
       for(char c:s.toCharArray()){
           int p=map.getOrDefault(c,0)+1;
           map.put(c,p);
       }
       List<Character> list=new ArrayList<Character>(map.keySet());
       Collections.sort(list,(a,b)->map.get(b)-map.get(a));
       StringBuffer sb=new StringBuffer();
       int size=list.size();
       for(int i=0;i<size;i++){
           char c=list.get(i);
           int p=map.get(c);
           while(p>0){
               sb.append(c);
               p--;
           }
       }
       return sb.toString();
    }
}
