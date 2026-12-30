# class Solution {
#     public String kthDistinct(String[] arr, int k) {
#         Map<String, Integer> freq = new LinkedHashMap<>();

#         for (String scores : arr) {
#             freq.put(scores, freq.getOrDefault(scores, 0) + 1);
#         }
#         List<String> f = new ArrayList<>();
#           for (Map.Entry<String, Integer> entry : freq.entrySet()) {
#         //     System.out.println(entry.getKey() + " -> " + entry.getValue());
#                 if (entry.getValue()==1){
#                     f.add(entry.getKey());
#                 }
#          }
#         if(f.size()<k){
#             return "";
#         }
#         else{
#             return f.get(k-1);
#         }

#     }
# }


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        h = Counter(arr)
        # print(h)
        for i in arr:
            if h[i]==1:
                k-=1
            if k==0:
                return i
        return ""