#include <bits/stdc++.h>


using namespace std;
//Problem No:-58A
#define fastio ios::sync_with_stdio(false); cin.tie(nullptr);
#define ll long long
#define all(x) (x).begin(), (x).end()
#define pb push_back
#define F first
#define S second
#define yes cout<<"YES"<<endl;
#define no cout<<"NO"<<endl;
#define rep(i,n) for(ll i=0;i<(n);++i)

using ull = unsigned long long;
using ld = long double;
using pii = pair<ll, ll>;
using pll = pair<ll, ll>;


const ll INF = 1e9;
const ll LINF = 1e18;
const ll MOD = 1e9+7;


bool solve(string s){
	string hello = "hello";
	int curr = 0;

	for(char ch : s){
		if(ch == hello[curr]){
			curr++;
		}
		if(curr ==5){
			return true;
		}
	}

	return false ;
   
    
}


int main() {
	 #ifndef ONLINE_JUDGE
    freopen("i.txt", "r", stdin);
//    freopen("o.txt", "w", stdout);
    #endif

    fastio;
       string s;
	   cin>>s;
	   if(solve(s)){
			yes;
	   }
	   else{
		no;
	   }
    

    return 0;
}