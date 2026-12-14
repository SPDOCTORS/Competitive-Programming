#include <bits/stdc++.h>  
#define int long long
//#define endl ‘\n’
//using lli=long long;
//using fd=long double;
using namespace std;

int mod= 1e9 +7;

int gcd(int a, int b)
{
    if(a==0)    return b;
    return gcd(b%a,a);
}

void solve()                
{
            
    vector <int> arr(3,0);
    cin>>arr[0] >>arr[1] >>arr[2];
    sort(arr.begin(), arr.end());
    while(arr[0] + arr[1] < arr[2])
    {
        arr[2]=arr[0]+arr[1];
        sort(arr.begin(), arr.end());
    }
    cout<<arr[2]-arr[0] <<endl;
}
signed main() {
    
    // ios_base::sync_with_studio(false);
    // cin.tie(0);cin.tie(0);
    
    
    int t;
    cin>>t;
    while(t--)
    {
    solve();
    }
    return 0;
}