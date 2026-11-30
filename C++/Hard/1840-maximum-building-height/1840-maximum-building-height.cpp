class Solution {
public:
    int maxBuilding(int n, vector<vector<int>>& restrictions) {
        int ans = 0;
        if(restrictions.size() == 0){return n-1;}
        restrictions.push_back({1, 0});
        restrictions.push_back({n, n-1});
        sort(restrictions.begin(), restrictions.end());
        for (int i = 1; i < restrictions.size(); i++) {
            int dist = restrictions[i][0] - restrictions[i - 1][0];

            restrictions[i][1] = min(
                restrictions[i][1],
                restrictions[i - 1][1] + dist
            );
        }
        for (int i = restrictions.size() - 2; i >= 0; i--) {
            int dist = restrictions[i + 1][0] - restrictions[i][0];

            restrictions[i][1] = min(
                restrictions[i][1],
                restrictions[i + 1][1] + dist
            );
        }
        for(int i = 0; i+1 < restrictions.size(); i++){
            int pos1 = restrictions[i][0];
            int pos2 = restrictions[i+1][0];
            int re1 = restrictions[i][1];
            int re2 = restrictions[i+1][1];
            int dist = pos2 - pos1;
            int tmp = (re1 + re2 + dist) / 2;
            ans =max(ans,tmp);
        }
        // int lastPos = restrictions.back()[0];
        // int lastHeight = restrictions.back()[1];

        // ans = max(ans, lastHeight + n - lastPos);
        return ans;
    }
}; 