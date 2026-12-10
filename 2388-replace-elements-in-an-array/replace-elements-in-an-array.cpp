class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) 
    {
        map<int,int>mp;
        int n = nums.size();
        for(int i = 0; i < n; i++)
            mp[nums[i]] = i;
        for(int i = 0; i < operations.size(); i++)
        {
            int u = operations[i][0], v = operations[i][1];
            nums[mp[u]] = v;
            mp[v] = mp[u];
        }
        return nums;
    }
};