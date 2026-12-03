#include <functional>
class Solution {
public:
    long long find(vector<int>& nums,int& k) {
        long long ans = 0;
        for(int i=0;i<nums.size();i++) {
            ans+=(nums[i] + k - 1)/k;
        }
        return ans;
    }
    int minEatingSpeed(vector<int>& piles, int h) {
        int low = 1;
        int high = *max_element(piles.begin(),piles.end());
        while(low<=high) {
            int mid = (low + high)/2;
            long long res = find(ref(piles),ref(mid));
            if (res<=h) {
                high = mid - 1;
            }
            else {
                low = mid + 1;
            }
        }
        return low;
    }
};