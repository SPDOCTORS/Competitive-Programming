#include <bits/stdc++.h>
using namespace std;

int main() {
	int t;
	cin >> t;
	while(t--){
	    int n;
	    cin >> n;
	    vector<int> nums(n);
	    for(int i = 0; i < n; i++) cin >> nums[i];
	    int current = nums[0], best = nums[0];
	    vector<bool> fg(n);
	    for(int i = 0; i < n; i++) {
	        if(nums[i] % 2 == 0) fg[i] = 0;
	            else fg[i] = 1;
	    }
	    
    for (int i = 1; i < n; i++) {
        if (current > 0 && fg[i] != fg[i - 1])
            current += nums[i];  
        else
            current = nums[i];    
        best = max(best, current);
    }
    
    cout << best << endl;
	}
}