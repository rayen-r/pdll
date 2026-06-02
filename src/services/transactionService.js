import api from './api'

export const predictTransaction = async (transactionData) => {
  const response = await api.post('/predict', transactionData)
  return response.data
}

export const getSampleTransactions = async () => {
  const response = await api.get('/sample-data')
  return response.data
}

export const getModelInfo = async () => {
  const response = await api.get('/model-info')
  return response.data
}