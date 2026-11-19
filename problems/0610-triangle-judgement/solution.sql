select x,y,z,if(
z-y<x 
and x-y<z 
and y-z<x,'Yes','No') triangle
from Triangle
