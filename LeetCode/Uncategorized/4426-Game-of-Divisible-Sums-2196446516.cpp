class Solution {
    using ll = long long ;
    int n;
    vector<vector<ll>> dp;
    long long solve(int i ,int j , vector<int> &nums){
        if(i>=n)return 0;
        if(i==n-1){
            if(j==0)return 1LL*nums[n-1];
            else return -1LL*nums[n-1];
        }
        if(dp[i][j]!=-1e15)return dp[i][j];
        long long ans;
        if(j==0){
            if(nums[i]%3==0){
                ans=solve(i+1,1-j,nums)+nums[i];
            }
            else{
                ans=solve(i+1,j,nums)+nums[i];
            }
            if((nums[i]+nums[i+1])%3==0){
                ans=max(ans,solve(i+2,1-j,nums)+nums[i]+nums[i+1]);
            }
            else{
                ans=max(ans,solve(i+2,j,nums)+nums[i]+nums[i+1]);
            }
        }
        else{
            if(nums[i]%3==0){
                ans=solve(i+1,1-j,nums)-nums[i];
            }
            else{
                ans=solve(i+1,j,nums)-nums[i];
            }
            if((nums[i]+nums[i+1])%3==0){
                ans=min(ans,solve(i+2,1-j,nums)-nums[i]-nums[i+1]);
            }
            else{
                ans=min(ans,solve(i+2,j,nums)-nums[i]-nums[i+1]);
            }
        }
        return dp[i][j]=ans;
    }
public:
    long long maxDifference(vector<int>& nums) {
        n = nums.size();
        dp.assign(n+1,vector<ll>(2,-1e15));
        return solve(0,0,nums);
    }
};