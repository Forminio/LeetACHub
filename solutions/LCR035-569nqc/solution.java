class Solution {
    public int findMinDifference(List<String> timePoints) {
        int res=1440;
        if(timePoints.size()>res)
            return 0;
        Collections.sort(timePoints);
        int time=getTime(timePoints.get(0));
        for(int i=1;i<timePoints.size();i++) {
            res = Math.min(res, getTime(timePoints.get(i)) - getTime(timePoints.get(i - 1)));
            if (res == 0)
                return 0;
        }
        res=Math.min(res,getTime(timePoints.get(0))+1440-getTime(timePoints.get(timePoints.size()-1)));
        return res;
    }
    public int getTime(String str){
        return (str.charAt(0)*10+str.charAt(1)*1)*60+(str.charAt(3)*10+str.charAt(4));
    }
}
