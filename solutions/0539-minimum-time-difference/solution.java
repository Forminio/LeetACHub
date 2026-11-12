class Solution {
    public int findMinDifference(List<String> timePoints) {
        if(timePoints.size()>=1440)
        return 0;
        Collections.sort(timePoints);
        int res=1440;
        for(int i=1;i<timePoints.size();i++){
            res=Math.min(res,getTime(timePoints.get(i))-getTime(timePoints.get(i-1)));
        }
        res=Math.min(res,getTime(timePoints.get(0))+1440-getTime(timePoints.get(timePoints.size()-1)));
        return res;
    }
    public int getTime(String str){
        return ((str.charAt(0)-'0')*10+(str.charAt(1)-'0'))*60+((str.charAt(3)-'0')*10+str.charAt(4)-'0');
    }
}
