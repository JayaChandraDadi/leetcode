#include <unordered_map>
class TimeMap {
private:
    unordered_map<string,vector<pair<int,string>>> mp;
public:
    TimeMap() {
        
    }
    
    void set(string key, string value, int timestamp) {
        mp[key].push_back({timestamp,value});
    }
    
    string get(string key, int timestamp) {
        vector<pair<int,string>>& nums = mp[key];
        int low = 0;
        int high = nums.size() - 1;
        while(low<=high) {
            int mid = (low + high)/2;
            if (nums[mid].first>timestamp) {
                high = mid - 1;
            }
            else {
                low = mid + 1;
            }
        }
        if (high==-1) {
            return "";
        }
        return nums[high].second;
    }
};

/**
 * Your TimeMap object will be instantiated and called as such:
 * TimeMap* obj = new TimeMap();
 * obj->set(key,value,timestamp);
 * string param_2 = obj->get(key,timestamp);
 */