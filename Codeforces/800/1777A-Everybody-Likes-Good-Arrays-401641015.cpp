#include <bits/stdc++.h>
using namespace std;
void solve()
{
    int n;
    cin >> n;
    int k = 0;
    vector<long long> v(n);
    for (int i = 0; i < n; i++)
    {
        cin >> v[i];
    }
    for (int i = 0; i < n-1; i++)
    {
        if ((v[i] % 2 == 0 && v[i + 1] % 2 == 0) || (v[i] % 2 != 0 && v[i + 1] % 2 != 0))
        {
            v[i + 1] = v[i] * v[i + 1];
            k++;
        }
    }

    cout << k << "\n";
}
int main()
{
    // Fast I/O
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int t;
    cin >> t;
    while (t--)
    {
        solve();
    }

    return 0;
}