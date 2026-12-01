# Explain-this sample

**Prompt**

I know how promises work. Explain how this code keeps an old search result from replacing a new one.

```js
let next = 0;

async function search(query) {
  const current = ++next;
  const result = await fetchResults(query);
  if (current === next) {
    render(result);
  }
}
```
