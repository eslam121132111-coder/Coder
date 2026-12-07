olution:
#include <iostream>
using namespace std;
int main() {
int arr[8] = {5, -3, 7, -1, 0, 4, -2, 8};
int pos = 0, neg = 0;
for (int i = 0; i < 8; i++) {
if (arr[i] > 0)
pos++;
else if (arr[i] < 0) {
neg++;
arr[i] = 0;
}
}
cout << "Positive = " << pos << ", Negative = " << neg << endl;
cout << "Modified array in reverse: ";
for (int i = 7; i >= 0; i--)
cout << arr[i] << " ";
return 0;
}