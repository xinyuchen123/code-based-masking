/**
@ This is for (3, 2) - IPM scheme
@ We use the irreducible polynomial in AES
@ Wei Cheng, 2021-12-01
**/

//  load "ipm_n2_aes.m";

filename := "ipm_n2_aes.txt";
f := Open(filename, "w");

P<X>:=IrreduciblePolynomial(GF(2),8);
  P<X>:= X^8 + X^7 + X^5 + X^1 + 1;  // 其他不可约多项式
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

print "\n--------------------- Main program -----------------------";
print "--------------------- IPM with n=3 -----------------------";
n := 2;
max := <0,1000>;
for i:= 1 to 255 do
   

            H := Matrix(GF256, n-1, n, [ aa[i], 1]); //创建一个矩阵H
            D := LinearCode(H);  
            SubD := SubfieldRepresentationCode(D, GF(2));
            DualOfSubD := Dual(SubD);
            WeightDis := WeightDistribution(DualOfSubD)[2];
            a:=WeightDis
         
     if WeightDis[1] gt max[1] then//如果该码字的
		max := WeightDis;
		        PrintFile(filename, i);
                PrintFile(filename, WeightDis);
		//break;
	end if;
	if WeightDis[1] eq max[1] then
		if WeightDis[2] le max[2] then
			max := WeightDis;
			PrintFile(filename, i);
            PrintFile(filename, WeightDis);
	end if;
	end if;
      
         print i;
         print a;

    end for;
//end for;

//exit;
