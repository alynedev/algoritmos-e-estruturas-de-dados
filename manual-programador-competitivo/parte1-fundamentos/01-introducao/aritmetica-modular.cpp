// Calcula n! mod m aplicando o módulo a cada passo para evitar overflow
#include <bits/stdc++.h>

using namespace std;
typedef long long ll;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    int m;
    cin >> n >> m;

    ll x = 1;
    for (int i = 2; i <= n; i++) {
        x = (x * i) % m;
    }

    cout << "n! mod m = " << x % m << "\n";

    return 0;
}