#include <iostream>
#include <algorithm>
using namespace std;

int main(){
    int n, capacity;
    cout << "Enter the number of items: ";
    cin >> n;
    
    int weight[100], value[100];
    for(int i=0; i<n; i++){
        cout<<"Object "<< i+1 <<"\n";
        cout<<"Weight: ";
        cin >> weight[i];
        cout<<"Value: ";
        cin >> value[i];
    }
    
    cout << "Enter Knapsack Capacity: ";
    cin >> capacity;
    
    // Calculate value/weight ratio
    double ratio[100];
    for(int i=0; i<n; i++){
        ratio[i] = (double)value[i] / weight[i];
    }
    
    // Sort
    for(int i=0; i<n-1; i++){
        for(int j=1; j<n; j++){
            if(ratio[i] < ratio[j]){
                swap(ratio[i], ratio[j]);
                swap(weight[i], weight[j]);
                swap(value[i], value[j]);
            }
        }
    }
    
    // Greedy Method
    double totalValue = 0.0;
    for(int i=0; i < n; i++){
        
        if(capacity <= 0){
            cout << "Capacity should be >= 0" << endl;
            break;
        }
        
        if(weight[i] <= capacity){
            totalValue += value[i];
            capacity -= weight[i];
            
        }else{
            totalValue += value[i]* ((double)capacity/weight[i]);
            capacity = 0;
        }
    }
    
    cout << "Maximum Value in Knapsack = " << totalValue << endl;
    return 0;
}