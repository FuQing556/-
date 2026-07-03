import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
});

/**
 * 上传图片进行病虫害诊断
 */
export async function diagnose(imageFile, regionId = '') {
  const form = new FormData();
  form.append('image', imageFile);
  form.append('region_id', regionId);

  const { data } = await api.post('/diagnose', form, {
    headers: { 'Content-Type': 'multipart/form-data' },
  });
  return data;
}

/**
 * 获取知识库列表
 */
export async function getKnowledgeList(crop = '', search = '') {
  const params = {};
  if (crop) params.crop = crop;
  if (search) params.search = search;
  const { data } = await api.get('/knowledge', { params });
  return data;
}

/**
 * 获取病害详情
 */
export async function getKnowledgeDetail(diseaseName) {
  const { data } = await api.get(`/knowledge/${encodeURIComponent(diseaseName)}`);
  return data;
}

/**
 * 获取支持的作物列表
 */
export async function getCrops() {
  const { data } = await api.get('/crops');
  return data.crops;
}

/**
 * 获取地区树
 */
export async function getRegions() {
  const { data } = await api.get('/regions');
  return data.regions;
}

/**
 * 获取地区政策
 */
export async function getRegionPolicy(regionId) {
  const { data } = await api.get(`/regions/${regionId}/policy`);
  return data;
}
