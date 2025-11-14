#include<bits/stdc++.h>
using namespace std;
class Solution {
public:
    int orangesRotting(vector<vector<int>>& grid) {
        int n = grid.size();
        int m = grid[0].size();
        int time = 0;
        vector<pair<int,int>> directions = {{1,0}, {-1,0}, {0,1}, {0,-1}};
        
        while (true) {
            vector<pair<int,int>> to_rot;

            for (int i = 0; i < n; i++) {
                for (int j = 0; j < m; j++) {
                    if (grid[i][j] == 2) {
                        for (auto& d : directions) {
                            int ni = i + d.first;
                            int nj = j + d.second;
                            if (ni >= 0 && ni < n && nj >= 0 && nj < m && grid[ni][nj] == 1) {
                                to_rot.push_back({ni, nj});
                            }
                        }
                    }
                }
            }

            if (to_rot.empty()) break;

            for (auto& cell : to_rot) {
                grid[cell.first][cell.second] = 2;
            }

            time++;
        }

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (grid[i][j] == 1) return -1;
            }
        }
        return time;
    }
};