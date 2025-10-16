/**
@ This is for (3, 2) - IPM scheme
@ We use the irreducible polynomial in AES
@ Wei Cheng, 2021-12-01
**/

//  load "ipm_n3_aes.m";
filename := "ipm_n3_aes.txt";
f := Open(filename, "w");


print "\n--------------------- Main program -----------------------";
print "--------------------- IPM with n=3 -----------------------";

//P<X>:=IrreduciblePolynomial(GF(2),8);
  //P<X>:= X^8 + X^4 + X^3 + X^1 + 1;  // AES
//print "Irreducible Polynomial P<X> = ", P;
//GF256<X> := ext<GF(2)|P>;
irreduciblePolynomials := AllIrreduciblePolynomials(GF(2), 8);
print "irreduciblePolynomials",irreduciblePolynomials;

for si in irreduciblePolynomials do
      P<X>:=si;
      print "Irreducible Polynomial P<X> = ", P;
      GF256<X> := ext<GF(2)|P>;
Element2Integer := function(e)
    local s, p, res;
    s := ElementToSequence(e);
    p := 1;
    res := 0;
    for si in s do
        if si eq 1 then
            res := res+p;
        end if;
        p :=2*p;    //bit by bit
    end for;
    return res;
end function;

Integer2Element := function( i )
    local p, res;
    p := 0;
    res :=0;
    for j in [0..7] do
        if (i mod 2) eq 1 then
            res := res + X^p;
        end if;
        p := p+1;
        i := Floor(i/2);
    end for;
    return res;
end function;
aa:=[Integer2Element(i):i in [1..255]];


      
       n := 3;
       max := <0,1000>;
       for i:= 1 to 255 do
           for j:= i to 254 do
            H := Matrix(GF256, n-1, n, [1, aa[i], aa[j] ], [1, a[i]*a[i], a[j]*a[j]); //创建一个矩阵H
            D := LinearCode(H); //将矩阵转换成线性吗
            SubD := SubfieldRepresentationCode(D, GF(2));//获取子码
            DualOfSubD := Dual(SubD);//获取子码的对偶码
            WeightDis := WeightDistribution(DualOfSubD)[2];//计算对偶码的汉明重量
           if WeightDis[1] gt max[1] then //如果这个对偶码的汉明重量大于已经存在的最大值，那么用这个替换
                        max := WeightDis;
                        PrintFile(filename, i);
                        PrintFile(filename, j);       
                        PrintFile(filename, WeightDis);
           end if;
            if WeightDis[1] eq max[1] then //如果第一个参数相同在比较第二个参数显然第一个参数的优先级更高
	      if WeightDis[2] le max[2] then //如果当前第二个参数小于最小值用当前替换之前胡最小值
	         max := WeightDis;
	         PrintFile(filename, i);
                         PrintFile(filename, j);   
                         PrintFile(filename, WeightDis);
	end if;
             end if;
           end for;   
       end for;
     print max;//保存最后的值
end for;












