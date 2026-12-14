package main

import "fmt"

func main() {

	var x, n, i int
	
	fmt.Scan(&x,&n)
	
	for i = 1; i<=n; i++ {
		
		if  x%10 == 0 {
			x = x/10
			
		}else {
			x = x - 1
			
		}
		
	}
	
	fmt.Println(x)

}