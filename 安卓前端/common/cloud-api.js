/**
 * 禄命排盘 - 云端数据库接口模块
 * 支持MySQL云服务API
 */

class CloudDatabase {
    constructor() {
        this.config = {
            enabled: false,
            apiUrl: 'https://your-mysql-api.com',
            apiKey: '',
            syncInterval: 30000,
            timeout: 10000
        };
        this.syncTimer = null;
    }

    // 配置云端数据库
    configure(config) {
        Object.assign(this.config, config);
    }

    // 启用/禁用云端同步
    setEnabled(enabled) {
        this.config.enabled = enabled;
        
        if (enabled) {
            this.startSync();
        } else {
            this.stopSync();
        }
    }

    // 开始同步
    startSync() {
        if (this.syncTimer) {
            clearInterval(this.syncTimer);
        }

        // 立即同步一次
        this.sync();

        // 设置定时同步
        this.syncTimer = setInterval(() => {
            this.sync();
        }, this.config.syncInterval);

        console.log('云端同步已启动');
    }

    // 停止同步
    stopSync() {
        if (this.syncTimer) {
            clearInterval(this.syncTimer);
            this.syncTimer = null;
            console.log('云端同步已停止');
        }
    }

    // 同步数据到云端
    async syncToCloud(records) {
        if (!this.config.enabled) return { success: false, message: '云端同步未启用' };

        try {
            const response = await this.fetchWithTimeout(`${this.config.apiUrl}/sync`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${this.config.apiKey}`
                },
                body: JSON.stringify({ records })
            });

            if (!response.ok) {
                throw new Error(`HTTP ${response.status}: ${response.statusText}`);
            }

            const result = await response.json();
            console.log('云端同步成功:', result);
            return { success: true, data: result };
        } catch (error) {
            console.error('云端同步失败:', error);
            return { success: false, error: error.message };
        }
    }

    // 从云端获取数据
    async fetchFromCloud() {
        if (!this.config.enabled) return { success: false, data: [] };

        try {
            const response = await this.fetchWithTimeout(`${this.config.apiUrl}/records`, {
                headers: {
                    'Authorization': `Bearer ${this.config.apiKey}`
                }
            });

            if (!response.ok) {
                throw new Error(`HTTP ${response.status}: ${response.statusText}`);
            }

            const records = await response.json();
            return { success: true, data: records };
        } catch (error) {
            console.error('获取云端数据失败:', error);
            return { success: false, data: [], error: error.message };
        }
    }

    // 带超时的fetch
    async fetchWithTimeout(url, options = {}) {
        const timeout = this.config.timeout;
        
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), timeout);
        
        try {
            const response = await fetch(url, {
                ...options,
                signal: controller.signal
            });
            clearTimeout(timeoutId);
            return response;
        } catch (error) {
            clearTimeout(timeoutId);
            if (error.name === 'AbortError') {
                throw new Error('请求超时');
            }
            throw error;
        }
    }

    // 上传单条记录
    async uploadRecord(record) {
        if (!this.config.enabled) return { success: false, message: '云端同步未启用' };

        try {
            const response = await this.fetchWithTimeout(`${this.config.apiUrl}/records`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${this.config.apiKey}`
                },
                body: JSON.stringify(record)
            });

            if (!response.ok) {
                throw new Error(`HTTP ${response.status}: ${response.statusText}`);
            }

            const result = await response.json();
            return { success: true, data: result };
        } catch (error) {
            console.error('上传记录失败:', error);
            return { success: false, error: error.message };
        }
    }

    // 更新记录
    async updateRecord(id, updates) {
        if (!this.config.enabled) return { success: false, message: '云端同步未启用' };

        try {
            const response = await this.fetchWithTimeout(`${this.config.apiUrl}/records/${id}`, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${this.config.apiKey}`
                },
                body: JSON.stringify(updates)
            });

            if (!response.ok) {
                throw new Error(`HTTP ${response.status}: ${response.statusText}`);
            }

            const result = await response.json();
            return { success: true, data: result };
        } catch (error) {
            console.error('更新记录失败:', error);
            return { success: false, error: error.message };
        }
    }

    // 删除记录
    async deleteRecord(id) {
        if (!this.config.enabled) return { success: false, message: '云端同步未启用' };

        try {
            const response = await this.fetchWithTimeout(`${this.config.apiUrl}/records/${id}`, {
                method: 'DELETE',
                headers: {
                    'Authorization': `Bearer ${this.config.apiKey}`
                }
            });

            if (!response.ok) {
                throw new Error(`HTTP ${response.status}: ${response.statusText}`);
            }

            return { success: true };
        } catch (error) {
            console.error('删除记录失败:', error);
            return { success: false, error: error.message };
        }
    }

    // 搜索记录
    async searchRecords(keyword, filters = {}) {
        if (!this.config.enabled) return { success: false, data: [] };

        try {
            const params = new URLSearchParams({
                keyword,
                ...filters
            });

            const response = await this.fetchWithTimeout(`${this.config.apiUrl}/records/search?${params}`, {
                headers: {
                    'Authorization': `Bearer ${this.config.apiKey}`
                }
            });

            if (!response.ok) {
                throw new Error(`HTTP ${response.status}: ${response.statusText}`);
            }

            const records = await response.json();
            return { success: true, data: records };
        } catch (error) {
            console.error('搜索记录失败:', error);
            return { success: false, data: [], error: error.message };
        }
    }

    // 备份数据
    async backup() {
        if (!this.config.enabled) return { success: false, message: '云端同步未启用' };

        try {
            const response = await this.fetchWithTimeout(`${this.config.apiUrl}/backup`, {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${this.config.apiKey}`
                }
            });

            if (!response.ok) {
                throw new Error(`HTTP ${response.status}: ${response.statusText}`);
            }

            const result = await response.json();
            return { success: true, data: result };
        } catch (error) {
            console.error('备份失败:', error);
            return { success: false, error: error.message };
        }
    }

    // 恢复数据
    async restore(backupId) {
        if (!this.config.enabled) return { success: false, message: '云端同步未启用' };

        try {
            const response = await this.fetchWithTimeout(`${this.config.apiUrl}/restore/${backupId}`, {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${this.config.apiKey}`
                }
            });

            if (!response.ok) {
                throw new Error(`HTTP ${response.status}: ${response.statusText}`);
            }

            const result = await response.json();
            return { success: true, data: result };
        } catch (error) {
            console.error('恢复失败:', error);
            return { success: false, error: error.message };
        }
    }

    // 获取同步状态
    getStatus() {
        return {
            enabled: this.config.enabled,
            apiUrl: this.config.apiUrl,
            syncInterval: this.config.syncInterval,
            isSyncing: this.syncTimer !== null
        };
    }
}

// 全局实例
const cloudDB = new CloudDatabase();

// 自动初始化
if (typeof window !== 'undefined') {
    window.CloudDatabase = CloudDatabase;
    window.cloudDB = cloudDB;
}

// 导出
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { CloudDatabase, cloudDB };
}