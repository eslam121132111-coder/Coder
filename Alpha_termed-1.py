# i n c l u d e   < i o s t r e a m >u s i n g   n a m e s p a c e   s t d ;
i n t   m a i n ( )   {        i n t   a r r [ 8 ]   =   { 5 ,   - 3 ,   7 ,   - 1 ,   0 ,   4 ,   - 2 ,   8 } ;
        i n t   p o s   =   0 ,   n e g   =   0 ;
        f o r   ( i n t   i   =   0 ;   i   <   8 ;   i + + )   {                i f   ( a r r [ i ]   >   0 )
                        p o s + + ;                e l s e   i f   ( a r r [ i ]   <   0 )   {
                        n e g + + ;                        a r r [ i ]   =   0 ;
                }
        }
        c o u t   < <   " P o s i t i v e   =   "   < <   p o s   < <   " ,   N e g a t i v e   =   "   < <   n e g   < <   e n d l ;        c o u t   < <   " M o d i f i e d   a r r a y   i n   r e v e r s e :   " ;
        f o r   ( i n t   i   =   7 ;   i   > =   0 ;   i - - )                c o u t   < <   a r r [ i ]   < <   "   " ;
        r e t u r n   0 ;
}
Q
2
.  
W